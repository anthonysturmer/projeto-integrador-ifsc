
import sqlite3
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from database import conectar
from schemas import CadastroUsuario, LoginUsuario
from security import (
    TEMPO_TOKEN_MINUTOS,
    criar_token,
    password_hash,
    usuario_atual,
)


router = APIRouter(prefix="/api", tags=["Autenticação"])


@router.post("/usuarios", status_code=201)
def cadastrar_usuario(usuario: CadastroUsuario):
    email = str(usuario.email).strip().lower()
    senha_hash = password_hash.hash(usuario.senha)

    try:
        with conectar() as con:
            con.execute(
                """
                INSERT INTO usuarios (email, senha_hash)
                VALUES (?, ?)
                """,
                (email, senha_hash),
            )
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Este e-mail já está cadastrado",
        )

    return {"mensagem": "Usuário cadastrado com sucesso"}


@router.post("/login")
def login(usuario: LoginUsuario):
    email = str(usuario.email).strip().lower()

    with conectar() as con:
        resultado = con.execute(
            """
            SELECT id, senha_hash
            FROM usuarios
            WHERE email = ?
            """,
            (email,),
        ).fetchone()

    if resultado is None or not password_hash.verify(
        usuario.senha,
        resultado["senha_hash"],
    ):
        raise HTTPException(
            status_code=401,
            detail="E-mail ou senha incorretos",
        )

    return {
        "access_token": criar_token(resultado["id"]),
        "token_type": "bearer",
        "expires_in": TEMPO_TOKEN_MINUTOS * 60,
    }


@router.get("/me")
def meu_usuario(
    usuario_id: Annotated[int, Depends(usuario_atual)],
):
    return {"usuario_id": usuario_id}