from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    modelo = Column(String, nullable=False)
    capacidade_wh = Column(Integer, nullable=False)
    preco = Column(Float, nullable=False)
    estoque = Column(Integer, nullable=False)