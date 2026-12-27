import stat
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path

import pytest

from core.models import (
    ApiKeyLocation,
    Auth,
    AuthType,
    Body,
    BodyType,
    Environment,
    EnvironmentSet,
    ErrorKind,
    HistoryEntry,
    HttpMethod,
    KeyValue,
    RequestSpec,
)
from storage.json_store import JsonStore, StorageError
from storage.repositories import (
    EnvironmentRepository,
    HistoryRepository,
    SavedRequestRepository,
)

# Todos los campos distintos de su valor por defecto
FULL_SPEC = RequestSpec(
    method=HttpMethod.PUT,
    url="{{base_url}}/users",
    params=(KeyValue("q", "ñ", enabled=False),),
    headers=(KeyValue("X-A", "1"),),
    auth=Auth(
        type=AuthType.API_KEY,
        token="t",
        username="u",
        password="p",
        key_name="k",
        key_value="v",
        key_location=ApiKeyLocation.QUERY,
    ),
    body=Body(BodyType.FORM, text="x", form=(KeyValue("a", "b"),)),
    timeout_seconds=5.0,
    verify_ssl=False,
)


def make_entry(entry_id: str) -> HistoryEntry:
    return HistoryEntry(
        id=entry_id,
        sent_at=datetime.now(UTC),
        spec=FULL_SPEC,
        error_kind=ErrorKind.TIMEOUT,
    )


def test_files_are_private(tmp_path: Path) -> None:
    store = JsonStore(tmp_path / "data" / "file.json")

    store.write({"token": "secret"})

    assert stat.S_IMODE(store.path.stat().st_mode) == 0o600
    assert stat.S_IMODE(store.path.parent.stat().st_mode) == 0o700


def test_a_failed_write_keeps_the_previous_file(tmp_path: Path) -> None:
    store = JsonStore(tmp_path / "file.json")
    store.write([1])

    with pytest.raises(StorageError):
        store.write([1, object()])

    assert store.read() == [1]
    assert list(tmp_path.iterdir()) == [store.path]


@pytest.mark.parametrize("content", ["{broken", '[{"name": "sin id"}]', "[1]"])
def test_does_not_overwrite_a_damaged_file(
    tmp_path: Path,
    content: str,
) -> None:
    path = tmp_path / "saved_requests.json"
    path.write_text(content)
    repository = SavedRequestRepository(tmp_path)

    with pytest.raises(StorageError):
        repository.create("nueva", RequestSpec())

    assert path.read_text() == content


def test_saved_requests_survive_a_reload(tmp_path: Path) -> None:
    created = SavedRequestRepository(tmp_path).create("  Usuarios ", FULL_SPEC)

    assert created.name == "Usuarios"
    assert SavedRequestRepository(tmp_path).list_all() == (created,)


def test_updates_and_deletes_saved_requests(tmp_path: Path) -> None:
    repository = SavedRequestRepository(tmp_path)
    first = repository.create("uno", RequestSpec())
    second = repository.create("dos", RequestSpec())

    updated = repository.update(replace(first, name="UNO", spec=FULL_SPEC))
    repository.delete(second.id)

    assert repository.list_all() == (updated,)


def test_rejects_invalid_saved_requests(tmp_path: Path) -> None:
    repository = SavedRequestRepository(tmp_path)
    saved = repository.create("uno", RequestSpec())
    repository.delete(saved.id)

    with pytest.raises(StorageError):
        repository.update(saved)
    with pytest.raises(StorageError):
        repository.create("   ", RequestSpec())


def test_history_keeps_only_the_newest_entries(tmp_path: Path) -> None:
    history = HistoryRepository(tmp_path, limit=2)
    entries = [make_entry(str(number)) for number in range(3)]

    for entry in entries:
        history.add(entry)

    assert HistoryRepository(tmp_path).list_all() == (entries[2], entries[1])


def test_clearing_recovers_a_damaged_history(tmp_path: Path) -> None:
    (tmp_path / "history.json").write_text("{broken")
    history = HistoryRepository(tmp_path)

    history.clear()

    assert history.list_all() == ()


def test_environments_survive_a_reload(tmp_path: Path) -> None:
    environments = EnvironmentSet(
        environments=(
            Environment(
                "local",
                (
                    KeyValue("base_url", "localhost:8000"),
                    KeyValue("off", "x", enabled=False),
                ),
            ),
            Environment("prod", (KeyValue("base_url", "api.test"),)),
        ),
        active="local",
    )

    EnvironmentRepository(tmp_path).save(environments)
    loaded = EnvironmentRepository(tmp_path).load()

    assert loaded == environments
    assert loaded.active_variables() == {"base_url": "localhost:8000"}


@pytest.mark.parametrize(
    "environments",
    [
        EnvironmentSet((Environment("  "),)),
        EnvironmentSet((Environment("a"), Environment("a"))),
        EnvironmentSet((Environment("a"),), active="b"),
    ],
)
def test_rejects_invalid_environments(
    tmp_path: Path,
    environments: EnvironmentSet,
) -> None:
    with pytest.raises(StorageError):
        EnvironmentRepository(tmp_path).save(environments)
