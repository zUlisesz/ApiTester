"""Tablas de la base."""

from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    country: Mapped[str]
    birth_year: Mapped[int]

    books: Mapped[list["Book"]] = relationship(
        back_populates="author",
        order_by="Book.id",
    )


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    genre: Mapped[str]
    year: Mapped[int]
    pages: Mapped[int]
    price: Mapped[float]
    available: Mapped[bool]

    author: Mapped[Author] = relationship(back_populates="books")
