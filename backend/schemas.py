
from pydantic import BaseModel, EmailStr, Field


class CadastroUsuario(BaseModel):
    email: EmailStr
    senha: str = Field(min_length=8, max_length=128)


class LoginUsuario(BaseModel):
    email: EmailStr
    senha: str = Field(min_length=1, max_length=128)


class FavoritoInput(BaseModel):
    categoria: str
    card_id: int = Field(gt=0)