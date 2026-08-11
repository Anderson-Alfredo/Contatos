from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class UsuarioBase(BaseModel):
    nome: str
    data_nascimento: date
    peso: float
    altura: float
    cpf: str
    telefone: str
    email: EmailStr

class UsuarioCreate(UsuarioBase):
    pass

class UsuarioUpdate(BaseModel):
    nome: Optional[str] = None
    data_nascimento: Optional[date] = None
    peso: Optional[float] = None
    altura: Optional[float] = None
    cpf: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[EmailStr] = None

class UsuarioDelete(UsuarioBase):
    id: int

class UsuarioResponse(UsuarioBase):
    id: int