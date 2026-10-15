
from fastapi import APIRouter

from cards_service import carregar_cards


router = APIRouter(prefix="/api/cards", tags=["Cards"])


@router.get("/{categoria}")
def listar_cards(categoria: str):
    return carregar_cards(categoria)