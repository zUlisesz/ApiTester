"""La API de práctica, recorrida con el mismo cliente que usa la app."""

import json
import socket
import threading
import time
from collections.abc import Iterator
from dataclasses import replace
from pathlib import Path
from typing import Any

import pytest
import uvicorn
from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from core.http_client import HttpClient
from core.models import (
    ApiKeyLocation,
    Auth,
    AuthType,
    Body,
    BodyType,
    ErrorKind,
    HttpMethod,
    KeyValue,
    RequestError,
    RequestSpec,
    ResponseData,
)
from demo_api.app import create_app
from demo_api.database import create_db_engine
from demo_api.models import Book
from demo_api.seed import prepare_database

BEARER = Auth(type=AuthType.BEARER, token="demo-token")
NEW_BOOK = {
    "title": "Cuentos de prueba",
    "author_id": 1,
    "genre": "cuento",
    "year": 2000,
    "pages": 100,
    "price": 5.5,
}


@pytest.fixture
def api_url(tmp_path: Path) -> Iterator[str]:
    """Levanta la API en un puerto libre, con una base recién sembrada."""
    server = uvicorn.Server(
        uvicorn.Config(create_app(tmp_path / "test.db"), log_level="warning")
    )
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        thread = threading.Thread(
            target=server.run,
            kwargs={"sockets": [listener]},
            daemon=True,
        )
        thread.start()
        deadline = time.monotonic() + 5
        while not server.started:
            assert thread.is_alive() and time.monotonic() < deadline
            time.sleep(0.01)

        yield f"http://127.0.0.1:{listener.getsockname()[1]}"

        server.should_exit = True
        thread.join(timeout=5)


def send(
    client: HttpClient,
    url: str,
    method: HttpMethod = HttpMethod.GET,
    auth: Auth | None = None,
    payload: object = None,
) -> ResponseData:
    body = (
        Body()
        if payload is None
        else Body(type=BodyType.JSON, text=json.dumps(payload))
    )
    return client.send(
        RequestSpec(method=method, url=url, auth=auth or Auth(), body=body)
    )


def read(response: ResponseData) -> Any:
    return json.loads(response.text)


def test_lists_the_seeded_data(
    client: HttpClient,
    api_url: str,
) -> None:
    books = read(send(client, f"{api_url}/books"))
    authors = read(send(client, f"{api_url}/authors"))

    assert books["total"] == 30
    assert len(books["items"]) == 10
    assert len(authors) == 8


def test_filters_and_paginates(
    client: HttpClient,
    api_url: str,
) -> None:
    spec = RequestSpec(
        url=f"{api_url}/books",
        params=(
            KeyValue("genre", "cuento"),
            KeyValue("limit", "2"),
            KeyValue("offset", "2"),
        ),
    )

    page = read(client.send(spec))

    assert page["total"] == 9
    assert [book["genre"] for book in page["items"]] == ["cuento", "cuento"]


def test_searches_by_title_without_wildcards(
    client: HttpClient,
    api_url: str,
) -> None:
    assert read(send(client, f"{api_url}/books?q=aleph"))["total"] == 1
    assert read(send(client, f"{api_url}/books?q=%25"))["total"] == 0


def test_lists_the_books_of_an_author(
    client: HttpClient,
    api_url: str,
) -> None:
    books = read(send(client, f"{api_url}/authors/2/books"))

    assert {book["author"]["name"] for book in books} == {"Julio Cortázar"}
    assert send(client, f"{api_url}/authors/99").status_code == 404


def test_creates_changes_and_deletes_a_book(
    client: HttpClient,
    api_url: str,
) -> None:
    created = send(client, f"{api_url}/books", HttpMethod.POST, BEARER, NEW_BOOK)
    assert created.status_code == 201
    url = f"{api_url}/books/{read(created)['id']}"

    replaced = send(client, url, HttpMethod.PUT, BEARER, {**NEW_BOOK, "author_id": 2})
    assert read(replaced)["author"]["name"] == "Julio Cortázar"

    patched = send(client, url, HttpMethod.PATCH, BEARER, {"price": 7})
    assert (read(patched)["price"], read(patched)["pages"]) == (7, 100)

    assert send(client, url, HttpMethod.DELETE, BEARER).status_code == 204
    assert send(client, url).status_code == 404


@pytest.mark.parametrize(
    "changes",
    [{"title": None}, {"title": "  "}, {"pages": 0}, {"author_id": 99}],
)
def test_rejects_invalid_changes(
    client: HttpClient,
    api_url: str,
    changes: dict[str, object],
) -> None:
    response = send(client, f"{api_url}/books/1", HttpMethod.PATCH, BEARER, changes)

    assert response.status_code == 422


@pytest.mark.parametrize(
    ("method", "path"),
    [
        (HttpMethod.POST, "/books"),
        (HttpMethod.PUT, "/books/1"),
        (HttpMethod.PATCH, "/books/1"),
        (HttpMethod.DELETE, "/books/1"),
    ],
)
def test_writing_needs_the_token(
    client: HttpClient,
    api_url: str,
    method: HttpMethod,
    path: str,
) -> None:
    wrong = Auth(type=AuthType.BEARER, token="otro")

    for auth in (None, wrong):
        response = send(client, f"{api_url}{path}", method, auth, NEW_BOOK)
        assert response.status_code == 401


def test_login_with_a_form_returns_the_token(
    client: HttpClient,
    api_url: str,
) -> None:
    spec = RequestSpec(
        method=HttpMethod.POST,
        url=f"{api_url}/auth/login",
        body=Body(
            type=BodyType.FORM,
            form=(KeyValue("username", "demo"), KeyValue("password", "demo")),
        ),
    )

    assert read(client.send(spec))["access_token"] == "demo-token"


def test_basic_auth(
    client: HttpClient,
    api_url: str,
) -> None:
    auth = Auth(type=AuthType.BASIC, username="demo", password="demo")

    assert read(send(client, f"{api_url}/me", auth=auth)) == {"username": "demo"}
    assert send(client, f"{api_url}/me").status_code == 401


@pytest.mark.parametrize(
    ("location", "name"),
    [(ApiKeyLocation.HEADER, "X-API-Key"), (ApiKeyLocation.QUERY, "api_key")],
)
def test_api_key_in_header_or_query(
    client: HttpClient,
    api_url: str,
    location: ApiKeyLocation,
    name: str,
) -> None:
    auth = Auth(
        type=AuthType.API_KEY,
        key_name=name,
        key_value="demo-key",
        key_location=location,
    )

    assert read(send(client, f"{api_url}/stats", auth=auth))["books"] == 30
    wrong = replace(auth, key_value="otra")
    assert send(client, f"{api_url}/stats", auth=wrong).status_code == 401


def test_echo_returns_a_text_body(
    client: HttpClient,
    api_url: str,
) -> None:
    spec = RequestSpec(
        method=HttpMethod.POST,
        url=f"{api_url}/demo/echo",
        body=Body(type=BodyType.TEXT, text="canción"),
    )

    echo = read(client.send(spec))

    assert echo["body"] == "canción"
    assert echo["headers"]["content-type"].startswith("text/plain")


def test_slow_endpoint_triggers_the_timeout(
    client: HttpClient,
    api_url: str,
) -> None:
    spec = RequestSpec(
        url=f"{api_url}/demo/slow?seconds=1",
        timeout_seconds=0.2,
    )

    with pytest.raises(RequestError) as error:
        client.send(spec)

    assert error.value.kind is ErrorKind.TIMEOUT


def test_keeps_changes_until_reset(tmp_path: Path) -> None:
    engine = create_db_engine(tmp_path / "test.db")
    count = select(func.count()).select_from(Book)
    prepare_database(engine)
    with Session(engine) as session:
        session.execute(delete(Book).where(Book.id == 1))
        session.commit()

    prepare_database(engine)
    with Session(engine) as session:
        assert session.scalar(count) == 29

    prepare_database(engine, reset=True)
    with Session(engine) as session:
        assert session.scalar(count) == 30
    engine.dispose()
