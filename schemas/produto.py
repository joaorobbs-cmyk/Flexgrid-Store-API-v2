from pydantic import BaseModel


class ProdutoSchema(BaseModel):
    nome: str
    modelo: str
    capacidade_wh: int
    preco: float
    estoque: int