"""CRUD de libros. Leer es libre; escribir pide el token."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Response, status
from sqlalchemy import ColumnElement, func, select
from sqlalchemy.orm import Session, joinedload

from demo_api.database import SessionDep
from demo_api.models import Author, Book
from demo_api.schemas import BookIn, BookOut, BookPage, BookPatch
from demo_api.security import require_token

router = APIRouter(prefix="/books", tags=["books"])

BookId = Annotated[int, Path(ge=1, le=2**31)]
protected = [Depends(require_token)]


@router.get("")
def list_books(
    session: SessionDep,
    q: Annotated[str | None, Query(description="Parte del título")] = None,
    genre: str | None = None,
    author_id: Annotated[int | None, Query(ge=1, le=2**31)] = None,
    available: bool | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    offset: Annotated[int, Query(ge=0, le=2**31)] = 0,
) -> BookPage:
    filters: list[ColumnElement[bool]] = []
    if q:
        filters.append(Book.title.icontains(q, autoescape=True))
    if genre:
        filters.append(Book.genre == genre)
    if author_id is not None:
        filters.append(Book.author_id == author_id)
    if available is not None:
        filters.append(Book.available == available)

    books = session.scalars(
        select(Book)
        .options(joinedload(Book.author))
        .where(*filters)
        .order_by(Book.id)
        .limit(limit)
        .offset(offset)
    )
    total = session.scalar(select(func.count()).select_from(Book).where(*filters))
    return BookPage(
        total=total or 0,
        limit=limit,
        offset=offset,
        items=[BookOut.model_validate(book) for book in books],
    )


@router.get("/{book_id}")
def get_book(
    session: SessionDep,
    book_id: BookId,
) -> BookOut:
    return BookOut.model_validate(_find(session, book_id))


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    dependencies=protected,
)
def create_book(
    session: SessionDep,
    data: BookIn,
    response: Response,
) -> BookOut:
    _check_author(session, data.author_id)
    book = Book(**data.model_dump())
    session.add(book)
    session.commit()
    response.headers["Location"] = f"/books/{book.id}"
    return BookOut.model_validate(book)


@router.put(
    "/{book_id}",
    dependencies=protected,
)
def replace_book(
    session: SessionDep,
    book_id: BookId,
    data: BookIn,
) -> BookOut:
    return _update(session, book_id, data.model_dump())


@router.patch(
    "/{book_id}",
    dependencies=protected,
)
def update_book(
    session: SessionDep,
    book_id: BookId,
    data: BookPatch,
) -> BookOut:
    return _update(session, book_id, data.model_dump(exclude_unset=True))


@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=protected,
)
def delete_book(
    session: SessionDep,
    book_id: BookId,
) -> None:
    session.delete(_find(session, book_id))
    session.commit()


def _find(
    session: Session,
    book_id: int,
) -> Book:
    book = session.get(Book, book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No existe el libro con id {book_id}.",
        )
    return book


def _check_author(
    session: Session,
    author_id: int,
) -> None:
    if session.get(Author, author_id) is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=f"No existe el autor con id {author_id}.",
        )


def _update(
    session: Session,
    book_id: int,
    changes: dict[str, object],
) -> BookOut:
    book = _find(session, book_id)
    if isinstance(author_id := changes.get("author_id"), int):
        _check_author(session, author_id)
    for name, value in changes.items():
        setattr(book, name, value)
    # Al confirmar se descarta lo cargado, así que `author` se vuelve a leer
    session.commit()
    return BookOut.model_validate(book)
