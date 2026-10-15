
import sqlite3
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from cards_service import carregar_cards
from database import conectar
from schemas import FavoritoInput
from security import usuario_atual


router = APIRouter(prefix="/api/favoritos", tags=["Favoritos"])


@router.post("", status_code=201)
def adicionar_favorito(
    favorito: FavoritoInput,
    usuario_id: Annotated[int, Depends(usuario_atual)],
):
    categoria = favorito.categoria.lower()
    cards = carregar_cards(categoria)

    existe = any(
        card.get("id") == favorito.card_id
        for card in cards
    )

    if not existe:
        raise HTTPException(
            status_code=404,
            detail="Card não encontrado nessa categoria",
        )

    try:
        with conectar() as con:
            con.execute(
                """
                INSERT INTO favoritos (
                    usuario_id, categoria, card_id
                )
                VALUES (?, ?, ?)
                """,
                (usuario_id, categoria, favorito.card_id),
            )
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Este favorito já existe ou a conta não está disponível",
        )

    return {
        "mensagem": "Favorito adicionado",
        "categoria": categoria,
        "card_id": favorito.card_id,
    }


@router.get("")
def listar_favoritos(
    usuario_id: Annotated[int, Depends(usuario_atual)],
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

    cache_cards = {}
    favoritos = []

    for registro in registros:
        categoria = registro["categoria"]

        if categoria not in cache_cards:
            cache_cards[categoria] = carregar_cards(categoria)

        card = next(
            (
                item
                for item in cache_cards[categoria]
                if item.get("id") == registro["card_id"]
            ),
            None,
        )

        if card is not None:
            favoritos.append({
                **card,
                "categoria": categoria,
            })

    return favoritos


@router.delete("/{categoria}/{card_id}")
def remover_favorito(
    categoria: str,
    card_id: int,
    usuario_id: Annotated[int, Depends(usuario_atual)],
):
    categoria = categoria.lower()

    with conectar() as con:
        resultado = con.execute(
            """
            DELETE FROM favoritos
            WHERE usuario_id = ?
              AND categoria = ?
              AND card_id = ?
            """,
            (usuario_id, categoria, card_id),
        )

        removido = resultado.rowcount > 0

    if not removido:
        raise HTTPException(
            status_code=404,
            detail="Favorito não encontrado",
        )

    return {"mensagem": "Favorito removido"}