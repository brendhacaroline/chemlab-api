# ChemLab API

ChemLab API é uma REST API desenvolvida com FastAPI para gestão de experiências laboratoriais, reagentes e resultados.

O projeto foi criado como exercício prático para aplicar conceitos de backend, validação de dados, integração com base de dados relacional e criação de endpoints REST.

## Tecnologias utilizadas

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Alembic
- Uvicorn
- Postman
- Swagger UI

## Funcionalidades

- Registar experiências laboratoriais
- Gerir reagentes
- Associar reagentes a experiências
- Guardar resultados das experiências
- Pesquisar experiências por pH, temperatura, data e reagente
- Pesquisar reagentes por nome, fórmula química, unidade, quantidade e concentração
- Consultar detalhes completos de uma experiência, incluindo reagentes e resultados
- Atualizar e apagar experiências, reagentes e resultados
- Gerir estrutura da base de dados com Alembic

## Estrutura do projeto

```text
chemlab-api/
│
├── main.py
├── requirements.txt
├── .env.example
├── alembic.ini
│
├── alembic/
│   ├── env.py
│   └── versions/
│
└── app/
    ├── database.py
    ├── schemas.py
    │
    ├── models/
    │   ├── db_experiment.py
    │   ├── db_reagents.py
    │   ├── db_experimentReagent.py
    │   └── db_results.py
    │
    └── routers/
        ├── experiments.py
        ├── reagents.py
        ├── experiment_reagents.py
        └── results.py
```

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/chemlab-api.git
```

### 2. Entrar na pasta do projeto

```bash
cd chemlab-api
```

### 3. Criar ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar ambiente virtual no Windows

```bash
venv\Scripts\activate
```

### 5. Instalar dependências

```bash
pip install -r requirements.txt
```

### 6. Criar a base de dados PostgreSQL

Criar uma base de dados chamada:

```text
chemlab_db
```

### 7. Criar o ficheiro `.env`

Criar um ficheiro `.env` com base no `.env.example`:

```env
DATABASE_URL=postgresql+psycopg://postgres:sua_senha@127.0.0.1:5432/chemlab_db
```

### 8. Aplicar migrations com Alembic

```bash
alembic upgrade head
```

### 9. Executar a API

```bash
uvicorn main:app --reload
```

### 10. Aceder à documentação

```text
http://127.0.0.1:8000/docs
```

## Endpoints principais

### Experiências

```http
POST /experiments/
GET /experiments/
GET /experiments/{experiment_id}
GET /experiments/{experiment_id}/details
PUT /experiments/{experiment_id}
DELETE /experiments/{experiment_id}
```

### Reagentes

```http
POST /reagents/
GET /reagents/
GET /reagents/{reagent_id}
PUT /reagents/{reagent_id}
DELETE /reagents/{reagent_id}
```

### Associação de reagentes a experiências

```http
POST /experiments/{experiment_id}/reagents
GET /experiments/{experiment_id}/reagents
```

### Resultados

```http
POST /experiments/{experiment_id}/results
GET /experiments/{experiment_id}/results
PUT /results/{result_id}
DELETE /results/{result_id}
```

## Exemplos de uso

### Criar uma experiência

```json
{
  "title": "Síntese de biodiesel",
  "objective": "Produzir biodiesel a partir de óleo vegetal",
  "date": "2026-06-08",
  "temperature": 60,
  "pressure": 1,
  "ph": 7.2,
  "notes": "Reação realizada durante 2 horas"
}
```

### Criar um reagente

```json
{
  "name": "Metanol",
  "chemical_formula": "CH3OH",
  "concentration": 99.8,
  "available_quantity": 500,
  "unit": "mL"
}
```

### Associar reagente a uma experiência

```json
{
  "reagent_id": 1,
  "quantity_used": 50,
  "unit": "mL"
}
```

### Criar resultado

```json
{
  "yield_percentage": 82.5,
  "product_obtained": "Biodiesel",
  "purity": 95.3,
  "comments": "Produto obtido com boa separação de fases"
}
```

## Exemplos de filtros

### Filtrar experiências por pH

```http
GET /experiments/?ph=7
```

### Filtrar experiências por temperatura

```http
GET /experiments/?min_temperature=20&max_temperature=80
```

### Filtrar experiências por data

```http
GET /experiments/?experiment_date=2026-06-08
```

### Filtrar experiências por reagente

```http
GET /experiments/?reagent_id=1
```

### Filtrar reagentes por nome

```http
GET /reagents/?name=metanol
```

### Filtrar reagentes por unidade

```http
GET /reagents/?unit=mL
```

## Documentação automática

A documentação da API é gerada automaticamente pelo FastAPI através do Swagger UI.

```text
http://127.0.0.1:8000/docs
```

## Objetivo do projeto

Este projeto foi desenvolvido para praticar criação de APIs REST, integração com PostgreSQL, modelagem de dados relacionais, validação com Pydantic, migrations com Alembic e organização de código backend em Python.