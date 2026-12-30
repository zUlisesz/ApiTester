"""Autores, solo lectura."""

from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from demo_api.database import SessionDep
from demo_api.models import Author
from demo_api.schemas import AuthorOut, BookOut

router = APIRouter(prefix="/authors", tags=["authors"])

AuthorId = Annotated[int, Path(ge=1, le=2**31)]


@router.get("")
def list_authors(session: SessionDep) -> list[AuthorOut]:
    authors = session.scalars(select(Author).order_by(Author.id))
    return [AuthorOut.model_validate(author) for author in authors]


@router.get("/{author_id}")
def get_author(
    session: SessionDep,
    author_id: AuthorId,
) -> AuthorOut:
    return AuthorOut.model_validate(_find(session, author_id))


@router.get("/{author_id}/books")
def list_author_books(
    session: SessionDep,
    author_id: AuthorId,
) -> list[BookOut]:
    return [BookOut.model_validate(book) for book in _find(session, author_id).books]


def _find(
    session: Session,
    author_id: int,
) -> Author:
    author = session.get(Author, author_id)
    if author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No existe el autor con id {author_id}.",
        )
    return author
