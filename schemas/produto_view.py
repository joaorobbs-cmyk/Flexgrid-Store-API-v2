from pydantic import BaseModel


class ProdutoViewSchema(BaseModel):
    id: int
    nome: str
    modelo: str
    capacidade_wh: int
    preco: float
    estoque: int


class ListagemProdutosSchema(BaseModel):
    produtos: list[ProdutoViewSchema]


def apresenta_produto(produto):
    return {
        "id": produto.id,
        "nome": produto.nome,
        "modelo": produto.modelo,
        "capacidade_wh": produto.capacidade_wh,
        "preco": produto.preco,
        "estoque": produto.estoque
    }


def apresenta_produtos(produtos):
    return {
        "produtos": [
            apresenta_produto(produto)
            for produto in produtos
        ]
    }