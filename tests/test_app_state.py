import asyncio
import json
from dataclasses import replace
from pathlib import Path

import pytest

from core.http_client import HttpClient
from core.models import BodyType, HttpMethod, KeyValue
from core.rows import edit_row
from services.request_service import RequestService
from state.app_state import AppState
from storage.repositories import EnvironmentRepository, HistoryRepository


@pytest.fixture
def state(
    client: HttpClient,
    tmp_path: Path,
) -> AppState:
    service = RequestService(
        client,
        HistoryRepository(tmp_path),
        EnvironmentRepository(tmp_path),
    )
    return AppState(service)


def test_send_stores_the_response(
    state: AppState,
    server_url: str,
) -> None:
    state.set_method(HttpMethod.DELETE)
    state.set_url(f"{server_url}/echo")

    asyncio.run(state.send())

    assert state.response is not None
    assert '"method": "DELETE"' in state.response.text
    assert (state.error, state.is_sending) == ("", False)


def test_a_failed_send_replaces_the_previous_response(
    state: AppState,
    server_url: str,
) -> None:
    state.set_url(server_url)
    asyncio.run(state.send())

    state.set_url("")
    asyncio.run(state.send())

    assert state.response is None
    assert state.error == "Escribe una URL."
    assert not state.is_sending


def test_ignores_a_second_send_while_one_is_running(
    state: AppState,
    server_url: str,
    tmp_path: Path,
) -> None:
    state.set_url(f"{server_url}/echo")
    state.is_sending = True

    asyncio.run(state.send())

    assert state.response is None
    assert not (tmp_path / "history.json").exists()


def test_edits_never_overwrite_each_other(state: AppState) -> None:
    # Dos cambios seguidos, sin que la pantalla se repinte entre ellos
    state.edit_auth(lambda auth: replace(auth, username="ana"))
    state.edit_auth(lambda auth: replace(auth, password="secreta"))
    state.edit_params(
        lambda rows: edit_row(rows, 0, lambda row: replace(row, key="page"))
    )
    state.edit_params(
        lambda rows: edit_row(rows, 0, lambda row: replace(row, value="2"))
    )

    assert (state.spec.auth.username, state.spec.auth.password) == ("ana", "secreta")
    assert state.spec.params == (KeyValue("page", "2"),)


def test_sends_what_the_editors_write(
    state: AppState,
    server_url: str,
) -> None:
    state.set_method(HttpMethod.POST)
    state.set_url(f"{server_url}/echo")
    state.edit_headers(lambda rows: (*rows, KeyValue("X-Test", "hola")))
    state.edit_body(lambda body: replace(body, type=BodyType.JSON, text='{"id": 7}'))

    asyncio.run(state.send())

    assert state.response is not None
    echo = json.loads(state.response.text)
    assert echo["headers"]["x-test"] == "hola"
    assert echo["body"] == '{"id": 7}'
