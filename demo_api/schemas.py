"""Lo que la API recibe y devuelve."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator

Id = Annotated[int, Field(ge=1, le=2**31)]
Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Year = Annotated[int, Field(ge=0, le=2100)]
Pages = Annotated[int, Field(ge=1, le=10_000)]
Price = Annotated[float, Field(ge=0, le=100_000)]


class AuthorOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    country: str
    birth_year: int


class BookIn(BaseModel):
    """Un libro completo: lo que piden POST y PUT."""

    title: Text
    author_id: Id
    genre: Text
    year: Year
    pages: Pages
    price: Price
    available: bool = True


class BookPatch(BaseModel):
    """Solo se cambian los campos que se envíen."""

    title: Text | None = None
    author_id: Id | None = None
    genre: Text | None = None
    year: Year | None = None
    pages: Pages | None = None
    price: Price | None = None
    available: bool | None = None

    @field_validator("*", mode="before")
    @classmethod
    def reject_null(cls, value: object) -> object:
        if value is None:
            raise ValueError("No puede ser null; omite el campo para no cambiarlo.")
        return value


class BookOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    genre: str
    year: int
    pages: int
    price: float
    available: bool
    author: AuthorOut


class BookPage(BaseModel):
    total: int
    limit: int
    offset: int
    items: list[BookOut]


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class User(BaseModel):
    username: str


class Stats(BaseModel):
    books: int
    authors: int
    average_price: float
    books_by_genre: dict[str, int]
