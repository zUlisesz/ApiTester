"""Endpoints para probar la app en sí, no los datos."""

import asyncio
from typing import Annotated

from fastapi import APIRouter, Query, Request
from pydantic import BaseModel

router = APIRouter(tags=["demo"])


class Echo(BaseModel):
    method: str
    query: list[tuple[str, str]]
    headers: dict[str, str]
    body: str


@router.get("/")
def index() -> dict[str, object]:
    return {
        "message": "API de práctica de API Tester",
        "docs": "/docs",
        "try": ["/books", "/authors", "/demo/echo", "/demo/slow?seconds=5"],
    }


@router.get("/demo/slow")
async def slow(
    seconds: Annotated[float, Query(ge=0, le=60)] = 5,
) -> dict[str, float]:
    """Tarda en contestar; con un timeout menor, la app debe avisar."""
    await asyncio.sleep(seconds)
    return {"waited_seconds": seconds}


@router.api_route(
    "/demo/echo",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
)
async def echo(request: Request) -> Echo:
    """Devuelve lo que recibió."""
    body = await request.body()
    return Echo(
        method=request.method,
        query=request.query_params.multi_items(),
        headers=dict(request.headers),
        body=body.decode("utf-8", errors="replace"),
    )
