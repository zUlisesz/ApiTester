"""Crea la aplicación FastAPI sobre una base SQLite."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

from demo_api.database import create_db_engine
from demo_api.routes import auth, authors, books, demo
from demo_api.seed import prepare_database


def create_app(
    db_path: Path,
    reset: bool = False,
) -> FastAPI:
    engine = create_db_engine(db_path)
    prepare_database(
        engine,
        reset=reset,
    )

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        yield
        engine.dispose()

    app = FastAPI(
        title="API de práctica",
        description="Libros y autores para probar API Tester.",
        lifespan=lifespan,
    )
    app.state.engine = engine
    for module in (auth, books, authors, demo):
        app.include_router(module.router)
    return app
