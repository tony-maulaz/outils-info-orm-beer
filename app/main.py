from fastapi import FastAPI

from app.logger import logger
from app.routes import router

app = FastAPI(
    title="Beer API",
    description="Exercise: build a REST API for beers using FastAPI and SQLAlchemy ORM.",
    version="0.1.0",
)


@app.get("/ping")
def ping() -> dict[str, str]:
    return {"status": "ok", "message": "API is running"}


app.include_router(router)
