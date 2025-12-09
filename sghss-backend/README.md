# SGHSS - Backend Prototype

Projeto protótipo do SGHSS (Sistema de Gestão Hospitalar e Serviços de Saúde) — Backend em FastAPI.

## Stack
- Python 3.11
- FastAPI
- PostgreSQL
- SQLAlchemy + Alembic
- Redis (background tasks)
- MinIO (S3 compatible storage) - dev

## Como rodar (com Docker)

1. Copie `.env.example` para `.env` e ajuste se necessário.
2. Rode: `docker-compose up --build`
3. A API ficará disponível em `http://localhost:8000`
4. Documentação interativa: `http://localhost:8000/docs`

## Estrutura principal
- app/
  - main.py
  - api/
  - models.py
  - schemas.py
  - db.py
  - core/
