"""Login y endpoints que piden Basic o API key."""

from typing import Annotated

from fastapi import APIRouter, Depends, Form
from sqlalchemy import func, select

from demo_api import security
from demo_api.database import SessionDep
from demo_api.models import Author, Book
from demo_api.schemas import Stats, Token, User

router = APIRouter(tags=["auth"])


@router.post("/auth/login")
def login(
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
) -> Token:
    """Cambia usuario y contraseña (formulario) por el token."""
    if (username, password) != (security.USERNAME, security.PASSWORD):
        raise security.unauthorized("Usuario o contraseña incorrectos.", "Bearer")
    return Token(access_token=security.TOKEN)


@router.get("/me")
def me(
    username: Annotated[str, Depends(security.require_basic)],
) -> User:
    return User(username=username)


@router.get(
    "/stats",
    dependencies=[Depends(security.require_api_key)],
)
def stats(session: SessionDep) -> Stats:
    by_genre = session.execute(
        select(Book.genre, func.count()).group_by(Book.genre).order_by(Book.genre)
    )
    average = session.scalar(select(func.avg(Book.price)))
    return Stats(
        books=session.scalar(select(func.count()).select_from(Book)) or 0,
        authors=session.scalar(select(func.count()).select_from(Author)) or 0,
        average_price=round(average or 0, 2),
        books_by_genre={genre: count for genre, count in by_genre},
    )
