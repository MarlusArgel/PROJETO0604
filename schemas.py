from pydantic import BaseModel, Field
from typing import List, Optional



class AlunoBase(BaseModel):
    nome: str
    email: str

class AlunoCreate(AlunoBase):
    pass

class AlunoResponse(AlunoBase):
    id: int

    class Config:
        from_attributes = True

class CursoBase(BaseModel):
    codigo: int
    titulo: str
    preco: float
    tipo: int = Field(..., description="1 = gratuito, 2 = pago") # Explicando o que é o tipo
    desconto_percentual: float = 0.0

class CursoCreate(CursoBase):
    pass

class CursoResponse(CursoBase):
    preco_final: float

    class Config:
        from_attributes = True

class PrecoUpdate(BaseModel):
    novo_preco: float
