"""Datos de ejemplo. Autores y títulos son reales; páginas y precios, inventados."""

from sqlalchemy import Engine, select
from sqlalchemy.orm import Session

from demo_api.models import Author, Base, Book

# (nombre, país, año de nacimiento, libros); cada libro:
# (título, género, año, páginas, precio, disponible)
_CATALOG = (
    (
        "Gabriel García Márquez",
        "Colombia",
        1927,
        (
            ("La hojarasca", "novela", 1955, 176, 11.50, True),
            ("El coronel no tiene quien le escriba", "novela", 1961, 112, 9.90, True),
            ("Cien años de soledad", "novela", 1967, 471, 18.90, True),
            ("Crónica de una muerte anunciada", "novela", 1981, 144, 10.50, False),
            ("El amor en los tiempos del cólera", "novela", 1985, 490, 17.50, True),
        ),
    ),
    (
        "Julio Cortázar",
        "Argentina",
        1914,
        (
            ("Bestiario", "cuento", 1951, 168, 10.90, True),
            ("Final del juego", "cuento", 1956, 200, 11.90, True),
            ("Las armas secretas", "cuento", 1959, 224, 12.50, False),
            ("Rayuela", "novela", 1963, 736, 21.00, True),
        ),
    ),
    (
        "Jorge Luis Borges",
        "Argentina",
        1899,
        (
            ("Historia universal de la infamia", "cuento", 1935, 136, 9.50, True),
            ("Ficciones", "cuento", 1944, 224, 13.90, True),
            ("El Aleph", "cuento", 1949, 216, 13.50, True),
            ("El libro de arena", "cuento", 1975, 184, 12.00, False),
        ),
    ),
    (
        "Isabel Allende",
        "Chile",
        1942,
        (
            ("La casa de los espíritus", "novela", 1982, 456, 16.90, True),
            ("De amor y de sombra", "novela", 1984, 320, 13.00, True),
            ("Eva Luna", "novela", 1987, 336, 13.20, False),
            ("Paula", "memorias", 1994, 368, 14.50, True),
        ),
    ),
    (
        "Juan Rulfo",
        "México",
        1917,
        (
            ("El llano en llamas", "cuento", 1953, 176, 11.00, True),
            ("Pedro Páramo", "novela", 1955, 136, 12.90, True),
            ("El gallo de oro", "novela", 1980, 134, 10.00, False),
        ),
    ),
    (
        "Mario Vargas Llosa",
        "Perú",
        1936,
        (
            ("La ciudad y los perros", "novela", 1963, 448, 15.90, True),
            ("La casa verde", "novela", 1966, 480, 16.00, False),
            ("Conversación en La Catedral", "novela", 1969, 672, 19.50, True),
            ("La fiesta del Chivo", "novela", 2000, 528, 17.90, True),
        ),
    ),
    (
        "Rosario Castellanos",
        "México",
        1925,
        (
            ("Balún Canán", "novela", 1957, 296, 12.80, True),
            ("Ciudad Real", "cuento", 1960, 192, 10.80, True),
            ("Oficio de tinieblas", "novela", 1962, 368, 14.00, False),
        ),
    ),
    (
        "Laura Esquivel",
        "México",
        1950,
        (
            ("Como agua para chocolate", "novela", 1989, 256, 12.50, True),
            ("La ley del amor", "novela", 1995, 272, 11.80, False),
            ("Malinche", "novela", 2006, 232, 13.40, True),
        ),
    ),
)


def prepare_database(
    engine: Engine,
    reset: bool = False,
) -> None:
    """Crea las tablas y carga los datos si la base está vacía."""
    if reset:
        Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        if session.scalar(select(Author.id).limit(1)) is not None:
            return
        session.add_all(_build_authors())
        session.commit()


def _build_authors() -> list[Author]:
    return [
        Author(
            name=name,
            country=country,
            birth_year=birth_year,
            books=[
                Book(
                    title=title,
                    genre=genre,
                    year=year,
                    pages=pages,
                    price=price,
                    available=available,
                )
                for title, genre, year, pages, price, available in books
            ],
        )
        for name, country, birth_year, books in _CATALOG
    ]
