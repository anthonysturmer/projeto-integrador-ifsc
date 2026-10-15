
import json
from pathlib import Path

from fastapi import HTTPException


BASE_DIR = Path(__file__).resolve().parent
DADOS_DIR = BASE_DIR / "cards"

ARQUIVOS_CATEGORIAS = {
    "praias": "praias.json",
    "parques": "parques.json",
    "historicos": "historicos.json",
    "trilhas": "trilhas.json",
    "gastronomia": "gastronomia.json",
    "hospedagens": "hospedagem.json",
}


def carregar_cards(categoria: str) -> list:
    categoria = categoria.lower()
    nome_arquivo = ARQUIVOS_CATEGORIAS.get(categoria)

    if not nome_arquivo:
        raise HTTPException(
            status_code=404,
            detail="Categoria não encontrada",
        )

    caminho = DADOS_DIR / nome_arquivo

    if not caminho.is_file():
        raise HTTPException(
            status_code=404,
            detail="Arquivo da categoria não encontrado",
        )

    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="O arquivo da categoria contém JSON inválido",
        )

    if not isinstance(dados, list):
        raise HTTPException(
            status_code=500,
            detail="O arquivo da categoria deve conter uma lista",
        )

    return dados