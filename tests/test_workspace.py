import asyncio
from pathlib import Path

import pytest

from core.http_client import HttpClient
from core.models import RequestSpec
from services.request_service import RequestService
from state.app_state import AppState
from state.dialog_state import DialogState
from state.environment_state import EnvironmentState
from state.library_state import LibraryState
from state.workspace import Workspace
from storage.repositories import (
    EnvironmentRepository,
    HistoryRepository,
    SavedRequestRepository,
)


@pytest.fixture
def workspace(
    client: HttpClient,
    tmp_path: Path,
) -> Workspace:
    history = HistoryRepository(tmp_path)
    environments = EnvironmentRepository(tmp_path)
    library = LibraryState(SavedRequestRepository(tmp_path), history)
    app = AppState(
        RequestService(client, history, environments),
        on_sent=library.refresh_history,
    )
    return Workspace(app, library, EnvironmentState(environments), DialogState())


def _save_as(
    workspace: Workspace,
    name: str,
) -> None:
    workspace.open_save_dialog()
    workspace.dialogs.set_save_name(name)
    workspace.save()


def test_saving_creates_a_request_and_links_the_editor_to_it(
    workspace: Workspace,
) -> None:
    workspace.app.set_url("localhost/users")

    _save_as(workspace, "Usuarios")

    (saved,) = workspace.library.saved
    assert (saved.name, saved.spec.url) == ("Usuarios", "localhost/users")
    assert workspace.app.saved_id == saved.id
    assert not workspace.app.has_unsaved_changes
    assert not workspace.is_dialog_open


def test_saving_again_updates_and_save_as_new_duplicates(
    workspace: Workspace,
) -> None:
    workspace.app.set_url("localhost/a")
    _save_as(workspace, "Uno")

    workspace.app.set_url("localhost/b")
    workspace.open_save_dialog()
    assert workspace.dialogs.save_name == "Uno"
    workspace.save()

    assert [item.spec.url for item in workspace.library.saved] == ["localhost/b"]

    workspace.open_save_dialog()
    workspace.dialogs.set_save_name("Dos")
    workspace.save_as_new()

    assert [item.name for item in workspace.library.saved] == ["Dos", "Uno"]


def test_an_empty_name_keeps_the_dialog_open_with_the_error(
    workspace: Workspace,
) -> None:
    _save_as(workspace, "   ")

    assert workspace.dialogs.save_name == "   "
    assert workspace.dialogs.save_error == "Ponle un nombre a la petición."
    assert workspace.library.saved == ()
    workspace.dialogs.set_save_name("Uno")
    assert not workspace.dialogs.save_error


def test_opening_another_request_asks_before_losing_changes(
    workspace: Workspace,
) -> None:
    workspace.app.set_url("localhost/sin-guardar")

    workspace.new_request()

    assert workspace.app.spec.url == "localhost/sin-guardar"
    assert workspace.dialogs.confirmation is not None
    workspace.confirm()
    assert workspace.app.spec == RequestSpec()
    assert workspace.dialogs.confirmation is None


def test_opening_without_changes_does_not_ask(workspace: Workspace) -> None:
    workspace.app.set_url("localhost/a")
    _save_as(workspace, "Uno")

    workspace.new_request()

    assert workspace.dialogs.confirmation is None
    workspace.open_saved(workspace.library.saved[0])
    assert workspace.app.spec.url == "localhost/a"
    assert workspace.app.saved_id == workspace.library.saved[0].id


def test_a_send_refreshes_history_and_can_be_reopened(
    workspace: Workspace,
    server_url: str,
) -> None:
    workspace.app.set_url(f"{server_url}/echo")
    asyncio.run(workspace.app.send())

    # Ya está en el historial, así que no hay nada que perder
    assert not workspace.app.has_unsaved_changes
    workspace.new_request()
    workspace.open_history(workspace.library.history[0])

    assert workspace.app.spec.url == f"{server_url}/echo"
    assert workspace.app.response is None


def test_sending_does_not_save_the_changes_of_a_saved_request(
    workspace: Workspace,
    server_url: str,
) -> None:
    workspace.app.set_url(server_url)
    _save_as(workspace, "Uno")
    workspace.app.set_url(f"{server_url}/echo")

    asyncio.run(workspace.app.send())

    assert workspace.app.has_unsaved_changes


def test_nothing_is_opened_while_sending(workspace: Workspace) -> None:
    workspace.app.set_url("localhost/a")
    workspace.app.is_sending = True

    workspace.new_request()

    assert workspace.app.spec.url == "localhost/a"
    assert workspace.dialogs.confirmation is None


def test_deleting_the_open_request_keeps_it_in_the_editor(
    workspace: Workspace,
) -> None:
    workspace.app.set_url("localhost/a")
    _save_as(workspace, "Uno")

    workspace.delete_saved(workspace.library.saved[0])
    assert len(workspace.library.saved) == 1
    workspace.confirm()

    assert not workspace.library.saved
    assert (workspace.app.saved_id, workspace.app.spec.url) == ("", "localhost/a")


def test_clearing_history_needs_confirmation(
    workspace: Workspace,
    server_url: str,
) -> None:
    workspace.app.set_url(server_url)
    asyncio.run(workspace.app.send())

    workspace.clear_history()
    assert len(workspace.library.history) == 1
    workspace.confirm()

    assert not workspace.library.history


def test_the_shortcut_does_nothing_with_a_dialog_open(
    workspace: Workspace,
    server_url: str,
) -> None:
    workspace.app.set_url(server_url)

    workspace.open_save_dialog()
    asyncio.run(workspace.send_from_shortcut())
    assert workspace.app.response is None

    workspace.dialogs.close_save()
    asyncio.run(workspace.send_from_shortcut())
    assert workspace.app.response is not None


def test_a_damaged_file_is_reported_and_left_alone(
    workspace: Workspace,
    tmp_path: Path,
) -> None:
    path = tmp_path / "saved_requests.json"
    path.write_text("{roto", encoding="utf-8")

    workspace.library.refresh()
    _save_as(workspace, "Uno")

    assert "No se pudo leer" in workspace.library.saved_error
    assert "No se pudo leer" in workspace.dialogs.save_error
    assert path.read_text(encoding="utf-8") == "{roto"
