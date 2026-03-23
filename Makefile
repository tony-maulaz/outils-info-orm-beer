start:
	docker compose up --build -d
	docker compose exec api sh -lc "uv sync --no-dev --frozen || uv sync --no-dev"
	docker compose exec api sh -lc "uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

db:
	docker compose exec api sh -lc "uv run python -c 'from app.db import init_db; init_db()'"

stop:
	docker compose down -v
