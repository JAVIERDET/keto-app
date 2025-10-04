.PHONY: dev.up dev.down dev.logs dev.api db.migrate db.revise seed codegen test.api

dev.up:
\tdocker compose -f infra/docker/docker-compose.yml --profile core up -d

dev.down:
\tdocker compose -f infra/docker/docker-compose.yml down -v

dev.logs:
\tdocker compose -f infra/docker/docker-compose.yml logs -f

dev.api:
\tcd apps/api && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

db.migrate:
\tcd apps/api && alembic upgrade head

db.revise:
\tcd apps/api && alembic revision --autogenerate -m "$(m)"

seed:
\tpython infra/scripts/seed.py

codegen:
\tpython tools/codegen/openapi_codegen.py

test.api:
\tcd apps/api && pytest -q
