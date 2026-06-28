from flask_openapi3 import OpenAPI, Info
from flask_cors import CORS
from database.config import engine, SessionLocal
from model.produto import Base, Produto
from schemas import (
    ProdutoSchema,
    ProdutoBuscaSchema,
    ProdutoDelSchema,
    ProdutoUpdateSchema,
    apresenta_produto,
    apresenta_produtos
)

info = Info(
    title="Flexgrid Store API",
    version="1.0.0"
)

app = OpenAPI(__name__, info=info)
print(CORS)
CORS(app)

Base.metadata.create_all(engine)

@app.get("/")
def home():
    return {
        "mensagem": "API Flexgrid funcionando!"
    }
@app.post("/produto")
def cadastrar_produto(body: ProdutoSchema):

    db = SessionLocal()

    produto = Produto(
        nome=body.nome,
        modelo=body.modelo,
        capacidade_wh=body.capacidade_wh,
        preco=body.preco,
        estoque=body.estoque
    )

    db.add(produto)
    db.commit()
    db.refresh(produto)

    return apresenta_produto(produto), 201

@app.get("/produto")
def buscar_produto_por_id(query: ProdutoBuscaSchema):

    db = SessionLocal()

    produto = db.query(Produto).filter(Produto.id == query.id).first()

    if produto is None:
        return {"mensagem": "Produto não encontrado"}, 404

    return apresenta_produto(produto), 200

@app.get("/produtos")
def listar_produtos():

    db = SessionLocal()

    produtos = db.query(Produto).all()

    return apresenta_produtos(produtos), 200

@app.delete("/produto")
def deletar_produto(query: ProdutoDelSchema):

    db = SessionLocal()

    produto = db.query(Produto).filter(Produto.id == query.id).first()

    if produto is None:
        return {"mensagem": "Produto não encontrado"}, 404

    db.delete(produto)
    db.commit()

    return {
        "mensagem": "Produto removido com sucesso"
    }, 200

@app.put("/produto")
def atualizar_produto(body: ProdutoUpdateSchema):

    db = SessionLocal()

    produto = db.query(Produto).filter(Produto.id == body.id).first()

    if produto is None:
        return {"mensagem": "Produto não encontrado"}, 404

    produto.nome = body.nome
    produto.modelo = body.modelo
    produto.capacidade_wh = body.capacidade_wh
    produto.preco = body.preco
    produto.estoque = body.estoque

    db.commit()
    db.refresh(produto)

    return apresenta_produto(produto), 200


if __name__ == "__main__":
    app.run(debug=True)