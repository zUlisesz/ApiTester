from dataclasses import replace
from pathlib import Path

import pytest

from core.models import Environment, EnvironmentSet, KeyValue
from core.rows import edit_row
from state.environment_state import EnvironmentState
from storage.repositories import EnvironmentRepository


@pytest.fixture
def repository(tmp_path: Path) -> EnvironmentRepository:
    repository = EnvironmentRepository(tmp_path)
    repository.save(
        EnvironmentSet(
            environments=(Environment("local"), Environment("prod")),
            active="prod",
        )
    )
    return repository


@pytest.fixture
def state(repository: EnvironmentRepository) -> EnvironmentState:
    state = EnvironmentState(repository)
    state.load()
    return state


def _names(environments: EnvironmentSet) -> list[str]:
    return [environment.name for environment in environments.environments]


def test_selecting_saves_the_active_environment(
    state: EnvironmentState,
    repository: EnvironmentRepository,
) -> None:
    state.select("local")

    assert repository.load().active == "local"
    assert state.current.active == "local"


def test_nothing_is_saved_until_the_draft_is(
    state: EnvironmentState,
    repository: EnvironmentRepository,
) -> None:
    state.open_editor()
    state.add()

    assert _names(repository.load()) == ["local", "prod"]
    state.close_editor()
    assert state.draft is None
    assert _names(repository.load()) == ["local", "prod"]


def test_saves_names_and_variables(
    state: EnvironmentState,
    repository: EnvironmentRepository,
) -> None:
    state.open_editor()
    state.add()
    state.rename("  pruebas ")
    state.edit_variables(
        lambda rows: edit_row(rows, 0, lambda row: replace(row, key="base_url"))
    )
    state.edit_variables(
        lambda rows: edit_row(rows, 0, lambda row: replace(row, value="localhost"))
    )
    state.save_draft()

    saved = repository.load()
    assert state.draft is None
    assert _names(saved) == ["local", "prod", "pruebas"]
    assert saved.environments[2].variables == (KeyValue("base_url", "localhost"),)
    assert saved.active == "prod"


def test_the_active_environment_survives_a_rename(
    state: EnvironmentState,
    repository: EnvironmentRepository,
) -> None:
    state.open_editor()
    assert state.editing == 1
    state.rename("producción")
    state.save_draft()

    assert repository.load().active == "producción"


def test_removing_environments_keeps_track_of_the_active_one(
    state: EnvironmentState,
    repository: EnvironmentRepository,
) -> None:
    state.open_editor()
    state.edit_index(0)
    state.remove()
    state.save_draft()
    assert (_names(repository.load()), repository.load().active) == (["prod"], "prod")

    state.open_editor()
    state.remove()
    state.save_draft()
    assert repository.load() == EnvironmentSet()


def test_duplicate_names_keep_the_editor_open(
    state: EnvironmentState,
    repository: EnvironmentRepository,
) -> None:
    state.open_editor()
    state.rename("local")
    state.save_draft()

    assert state.draft is not None
    assert state.draft_error == "Hay dos entornos con el mismo nombre."
    assert not state.error  # el aviso es del editor, no de la barra lateral
    assert _names(repository.load()) == ["local", "prod"]

    state.rename("otro")
    assert not state.draft_error


def test_the_first_environment_becomes_active(tmp_path: Path) -> None:
    state = EnvironmentState(EnvironmentRepository(tmp_path))

    state.open_editor()
    state.add()
    state.save_draft()

    assert state.current.active == "Entorno 1"


def test_a_damaged_file_is_never_overwritten(tmp_path: Path) -> None:
    path = tmp_path / "environments.json"
    path.write_text("{roto", encoding="utf-8")
    state = EnvironmentState(EnvironmentRepository(tmp_path))

    state.open_editor()
    state.select("")

    assert state.draft is None
    assert "No se pudo leer" in state.error
    assert path.read_text(encoding="utf-8") == "{roto"
