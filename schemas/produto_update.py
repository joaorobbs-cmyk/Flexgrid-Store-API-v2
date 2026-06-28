from pydantic import BaseModel

class ProdutoUpdateSchema(BaseModel):
    id: int
    nome: str
    modelo: str
    capacidade_wh: int
    preco: float
    estoque: int