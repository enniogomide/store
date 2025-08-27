
# Store Project – TDD

## 📘 Descrição ([English below](#-description))
Projeto desenvolvido durante o bootcamp DIO/Santander, com foco em back-end utilizando Python e o framework FastAPI.

O desenvolvimento seguiu a metodologia TDD (Test Driven Development) para a criação de um CRUD (Create, Read, Update, Delete) de produtos.

A persistência dos dados foi feita com o MongoDB, um banco de dados NoSQL orientado a documentos, que armazena os dados em formato JSON/BSON. A integração foi realizada utilizando o driver Motor, que permite operações assíncronas com MongoDB, garantindo melhor desempenho e escalabilidade. Cada produto é identificado por um UUID, assegurando unicidade e segurança na identificação dos registros.

Os testes automatizados foram implementados com pytest, utilizando as extensões pytest-asyncio para suportar testes assíncronos e pytest-cov para análise de cobertura de código. Os testes foram escritos antes da implementação das funcionalidades, seguindo os princípios do TDD, garantindo maior confiabilidade e manutenção do código.

O banco de dados MongoDB foi containerizado com Docker, permitindo fácil replicação e portabilidade do ambiente de dados. A configuração foi feita por meio de um arquivo docker-compose.yml, que define o serviço do MongoDB e suas dependências, facilitando o gerenciamento e a inicialização do banco em ambientes de desenvolvimento.

## ⚙️ Funcionalidades
- Criar produto
- Atualizar produto
- Excluir produto
- Consultar por ID
- Listar produtos com paginação e filtros por preço

## 📦 Entidade: Produto
- ID (UUID)
- Nome
- Quantidade
- Preço
- Status

## 📄 Informações Adicionais
- Dependências definidas em `poetry.toml`
- MongoDB via Docker (`docker-compose.yml`)

## 🧱 Estrutura do Projeto
```
Tdd_project
|-- store
|   |-- controllers
|   |-- core
|   |-- db
|   |-- models
|   |-- schemas
|   |-- usecases
|   |-- main.py
|   |-- routers.py
|-- tests
    |-- controllers
    |-- schemas
    |-- usecases
    |-- conftest.py
    |-- factories.py
```

## 📝 Comentários Adicionais
- Validação do campo "nome"
- Tratamento de exceções para filtros

## 🛠️ Instalação e Uso
```bash
pyenv install 3.13.3
pyenv local 3.13.3
poetry install
poetry shell
# ou .venv/scripts/activate no Windows
docker-compose up -d
uvicorn store.main:app --reload
```

Acesse: [http://localhost:8000](http://localhost:8000)
Documentação: [http://localhost:8000/docs](http://localhost:8000/docs)

### Testes
```bash
poetry run pytest --cov -v=store
```

## 🔗 Repositório (projeto disponibilizado pela treinamento)
[https://github.com/digitalinnovationone/store_api](https://github.com/digitalinnovationone/store_api)

---

## 📘 Description
(English)
Project developed during the DIO/Santander bootcamp, focused on back-end using Python and FastAPI.

The development followed the TDD (Test Driven Development) methodology to create a CRUD (Create, Read, Update, Delete) for products.

Data persistence was handled with MongoDB, a NoSQL document-oriented database storing data in JSON/BSON format. Integration was done using the Motor driver, enabling asynchronous operations with MongoDB for better performance and scalability. Each product is identified by a UUID, ensuring uniqueness and secure identification.

Automated tests were implemented with pytest, using pytest-asyncio for async test support and pytest-cov for code coverage analysis. Tests were written before implementing features, following TDD principles for better reliability and maintainability.

MongoDB was containerized with Docker, allowing easy replication and portability. Configuration was done via `docker-compose.yml`, defining MongoDB service and dependencies.

## ⚙️ Features
- Create product
- Update product
- Delete product
- Get product by ID
- List products with pagination and price filters

## 📦 Entity: Product
- ID (UUID)
- Name
- Quantity
- Price
- Status

## 📄 Additional Info
- Dependencies in `poetry.toml`
- MongoDB via Docker (`docker-compose.yml`)

## 🧱 Project Structure
```
Tdd_project
|-- store
|   |-- controllers
|   |-- core
|   |-- db
|   |-- models
|   |-- schemas
|   |-- usecases
|   |-- main.py
|   |-- routers.py
|-- tests
    |-- controllers
    |-- schemas
    |-- usecases
    |-- conftest.py
    |-- factories.py
```

## 📝 Additional Notes
- Product name field validation
- Exception handling for filters

## 🛠️ Installation and Usage
```bash
pyenv install 3.13.3
pyenv local 3.13.3
poetry install
poetry shell
# or .venv/scripts/activate on Windows
docker-compose up -d
uvicorn store.main:app --reload
```

Access: [http://localhost:8000](http://localhost:8000)
Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

### Run Tests
```bash
poetry run pytest --cov -v=store
```

## 🔗 Repository (final project made available)
[https://github.com/digitalinnovationone/store_api](https://github.com/digitalinnovationone/store_api)


# Test Report generated

![Relatorio de teste - cobertura](images/relatorio_cobertura.jpg)

# Project Docs

![DOCS do Projeto](images/docs_do_projeto.jpg)
