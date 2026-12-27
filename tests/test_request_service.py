import json
from dataclasses import dataclass
from pathlib import Path

import pytest

from core.http_client import HttpClient
from core.models import (
    Auth,
    AuthType,
    Body,
    BodyType,
    Environment,
    EnvironmentSet,
    ErrorKind,
    KeyValue,
    RequestError,
    RequestSpec,
)
from services.request_service import RequestService
from storage.repositories import EnvironmentRepository, HistoryRepository

AUTH = Auth(AuthType.BEARER, token="{{token}}")


@dataclass
class Setup:
    service: RequestService
    history: HistoryRepository


@pytest.fixture
def setup(
    client: HttpClient,
    server_url: str,
    tmp_path: Path,
) -> Setup:
    environments = EnvironmentRepository(tmp_path)
    variables = (
        KeyValue("base_url", server_url),
        KeyValue("token", "s3cr3t"),
    )
    environments.save(EnvironmentSet((Environment("test", variables),), active="test"))
    history = HistoryRepository(tmp_path)
    return Setup(RequestService(client, history, environments), history)


def test_sends_with_the_active_environment(setup: Setup) -> None:
    result = setup.service.send(RequestSpec(url="{{base_url}}/echo", auth=AUTH))

    received = json.loads(result.response.text)
    assert received["headers"]["authorization"] == "Bearer s3cr3t"
    assert result.history_warning == ""


def test_history_does_not_store_variable_values(
    setup: Setup,
    tmp_path: Path,
) -> None:
    spec = RequestSpec(url="{{base_url}}/missing", auth=AUTH)

    setup.service.send(spec)

    (entry,) = setup.history.list_all()
    assert (entry.spec, entry.status_code, entry.error_kind) == (spec, 404, None)
    assert "s3cr3t" not in (tmp_path / "history.json").read_text()


def test_records_requests_that_got_no_response(setup: Setup) -> None:
    spec = RequestSpec(url="{{base_url}}/slow", timeout_seconds=0.1)

    with pytest.raises(RequestError):
        setup.service.send(spec)

    (entry,) = setup.history.list_all()
    assert (entry.status_code, entry.error_kind) == (None, ErrorKind.TIMEOUT)


@pytest.mark.parametrize(
    "spec",
    [
        RequestSpec(url="{{unknown}}"),
        RequestSpec(url="{{base_url}}", body=Body(BodyType.JSON, text="{")),
    ],
)
def test_does_not_record_requests_that_were_never_sent(
    setup: Setup,
    spec: RequestSpec,
) -> None:
    with pytest.raises(RequestError):
        setup.service.send(spec)

    assert setup.history.list_all() == ()


def test_returns_the_response_even_if_history_fails(
    setup: Setup,
    tmp_path: Path,
) -> None:
    (tmp_path / "history.json").write_text("{broken")

    result = setup.service.send(RequestSpec(url="{{base_url}}/echo"))

    assert result.response.status_code == 200
    assert "history.json" in result.history_warning
