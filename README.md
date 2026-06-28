# Flexgrid Store - API

Este projeto foi desenvolvido como MVP da disciplina **Desenvolvimento Full Stack Básico** da PUC-Rio.

O objetivo desta API é disponibilizar os serviços responsáveis pelo gerenciamento dos produtos da aplicação **Flexgrid Store**.

A API foi desenvolvida utilizando Python, Flask-OpenAPI3 e SQLAlchemy, permitindo realizar operações de cadastro, consulta, atualização e exclusão de produtos armazenados em um banco de dados SQLite.

---

## Tecnologias utilizadas

* Python
* Flask
* Flask-OpenAPI3
* SQLAlchemy
* SQLite
* OpenAPI (Swagger)

---

## Funcionalidades

A API disponibiliza as seguintes operações:

* Cadastro de produtos (POST)
* Consulta de um produto (GET)
* Listagem de todos os produtos (GET)
* Atualização de produtos (PUT)
* Exclusão de produtos (DELETE)

---

## Como executar

Será necessário ter o Python instalado e todas as bibliotecas listadas no arquivo `requirements.txt`.

Recomenda-se utilizar um ambiente virtual (`venv`).

### Instalar as dependências

```bash
pip install -r requirements.txt
```

### Executar a aplicação

```bash
python app.py
```

A API será iniciada em:

```text
http://127.0.0.1:5000
```

A documentação da API (Swagger/OpenAPI) poderá ser acessada pelo navegador após a inicialização.

---

## Estrutura do projeto

```text
Flexgrid-Store-API-v2/

├── database/
├── model/
├── schemas/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Projeto relacionado

Front-End:

https://github.com/joaorobbs-cmyk/Flexgrid-Store-Front

---

## Autor

João Robbs
PUC-Rio
Disciplina: Desenvolvimento Full Stack Básico

