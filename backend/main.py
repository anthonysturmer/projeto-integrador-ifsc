import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path

import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr, Field
from pwdlib import PasswordHash

"""
para rodar:

export SECRET_KEY="chave"
uvicorn main:app --reload
"""

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "usuarios.db"
CARDS_DIR = BASE_DIR / "cards"

CATEGORIAS = {
    "praias": "praias.json",
    "parques": "parques.json",
    "historicos": "historicos.json",
    "trilhas": "trilhas.json",
    "gastronomia": "gastronomia.json",
    "hospedagem": "hospedagem.json",
}

SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("Defina a variável de ambiente SECRET_KEY.")

TOKEN_MINUTOS = 30
password_hash = PasswordHash.recommended()
bearer = HTTPBearer(auto_error=False)


@contextmanager
def conectar():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")

    try:
        yield con
        con.commit()
    finally:
        con.close()


def criar_tabelas():
    with conectar() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL UNIQUE,
                senha_hash TEXT NOT NULL
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS favoritos (
                usuario_id INTEGER NOT NULL,
                categoria TEXT NOT NULL,
                card_id INTEGER NOT NULL,
                PRIMARY KEY (usuario_id, categoria, card_id),
                FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE CASCADE
            )
        """)


def carregar_cards(categoria: str) -> list:
    arquivo = CATEGORIAS.get(categoria.lower())

    if not arquivo:
        raise HTTPException(404, "Categoria não encontrada")

    try:
        dados = json.loads(
            (CARDS_DIR / arquivo).read_text(encoding="utf-8")
        )
    except FileNotFoundError:
        raise HTTPException(404, "Arquivo da categoria não encontrado")
    except json.JSONDecodeError:
        raise HTTPException(500, "JSON da categoria inválido")

    if not isinstance(dados, list):
        raise HTTPException(500, "O arquivo deve conter uma lista")

    return dados


def criar_token(usuario_id: int) -> str:
    agora = datetime.now(timezone.utc)

    return jwt.encode(
        {
            "sub": str(usuario_id),
            "exp": agora + timedelta(minutes=TOKEN_MINUTOS),
        },
        SECRET_KEY,
        algorithm="HS256",
    )


def usuario_atual(credenciais=Depends(bearer)) -> int:
    if credenciais is None:
        raise HTTPException(401, "Autenticação necessária")

    try:
        usuario_id = int(
            jwt.decode(
                credenciais.credentials,
                SECRET_KEY,
                algorithms=["HS256"],
            )["sub"]
        )

        if usuario_id <= 0:
            raise ValueError

        return usuario_id

    except (jwt.InvalidTokenError, KeyError, TypeError, ValueError):
        raise HTTPException(401, "Token inválido ou expirado")


class Cadastro(BaseModel):
    email: EmailStr
    senha: str = Field(min_length=8, max_length=128)


class Login(BaseModel):
    email: EmailStr
    senha: str = Field(min_length=1, max_length=128)


class Favorito(BaseModel):
    categoria: str
    card_id: int = Field(gt=0)


criar_tabelas()

app = FastAPI(title="Guia de Florianópolis")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

app.mount(
    "/imagens",
    StaticFiles(directory=BASE_DIR / "imagens"),
    name="imagens",
)


@app.post("/api/usuarios", status_code=201)
def cadastrar(usuario: Cadastro):
    email = str(usuario.email).strip().lower()
    senha_hash = password_hash.hash(usuario.senha)

    try:
        with conectar() as con:
            con.execute(
                "INSERT INTO usuarios (email, senha_hash) VALUES (?, ?)",
                (email, senha_hash),
            )
    except sqlite3.IntegrityError:
        raise HTTPException(409, "Este e-mail já está cadastrado")

    return {"mensagem": "Usuário cadastrado com sucesso"}


@app.post("/api/login")
def login(usuario: Login):
    email = str(usuario.email).strip().lower()

    with conectar() as con:
        resultado = con.execute(
            "SELECT id, senha_hash FROM usuarios WHERE email = ?",
            (email,),
        ).fetchone()

    if resultado is None or not password_hash.verify(
        usuario.senha,
        resultado["senha_hash"],
    ):
        raise HTTPException(401, "E-mail ou senha incorretos")

    return {
        "access_token": criar_token(resultado["id"]),
        "token_type": "bearer",
        "expires_in": TOKEN_MINUTOS * 60,
    }


@app.get("/api/cards/{categoria}")
def listar_cards(categoria: str):
    return carregar_cards(categoria)


@app.post("/api/favoritos", status_code=201)
def adicionar_favorito(
    favorito: Favorito,
    usuario_id: int = Depends(usuario_atual),
):
    categoria = favorito.categoria.lower()

    if not any(
        card.get("id") == favorito.card_id
        for card in carregar_cards(categoria)
    ):
        raise HTTPException(404, "Card não encontrado nessa categoria")

    try:
        with conectar() as con:
            con.execute(
                """
                INSERT INTO favoritos
                    (usuario_id, categoria, card_id)
                VALUES (?, ?, ?)
                """,
                (usuario_id, categoria, favorito.card_id),
            )
    except sqlite3.IntegrityError:
        raise HTTPException(409, "Este favorito já existe")

    return {
        "mensagem": "Favorito adicionado",
        "categoria": categoria,
        "card_id": favorito.card_id,
    }


@app.get("/api/favoritos")
def listar_favoritos(
    usuario_id: int = Depends(usuario_atual),
):
    with conectar() as con:
        registros = con.execute(
            """
            SELECT categoria, card_id
            FROM favoritos
            WHERE usuario_id = ?
            ORDER BY categoria, card_id
            """,
            (usuario_id,),
        ).fetchall()

    cache = {}
    favoritos = []

    for registro in registros:
        categoria = registro["categoria"]

        if categoria not in cache:
            cache[categoria] = carregar_cards(categoria)

        card = next(
            (
                c
                for c in cache[categoria]
                if c.get("id") == registro["card_id"]
            ),
            None,
        )

        if card:
            favoritos.append({
                **card,
                "categoria": categoria,
            })

    return favoritos


@app.delete("/api/favoritos/{categoria}/{card_id}")
def remover_favorito(
    categoria: str,
    card_id: int,
    usuario_id: int = Depends(usuario_atual),
):
    categoria = categoria.lower()

    with conectar() as con:
        resultado = con.execute(
            """
            DELETE FROM favoritos
            WHERE usuario_id = ? AND categoria = ? AND card_id = ?
            """,
            (usuario_id, categoria, card_id),
        )

    if resultado.rowcount == 0:
        raise HTTPException(404, "Favorito não encontrado")

    return {"mensagem": "Favorito removido"}


DIST_DIR = BASE_DIR.parent / "frontend" / "dist"

if not (DIST_DIR / "index.html").is_file():
    raise RuntimeError(
        f"Frontend não encontrado em {DIST_DIR}. "
        "Execute 'npm run build' na pasta frontend."
    )

app.mount(
    "/",
    StaticFiles(directory=str(DIST_DIR), html=True),
    name="frontend",
)