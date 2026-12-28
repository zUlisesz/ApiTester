"""Punto de entrada: crea las dependencias y monta la interfaz."""

import os
from pathlib import Path

import flet as ft

from core.http_client import HttpClient
from services.request_service import RequestService
from state.app_state import AppState
from state.dialog_state import DialogState
from state.environment_state import EnvironmentState
from state.library_state import LibraryState
from state.workspace import Workspace
from storage.repositories import (
    DEFAULT_DATA_DIR,
    EnvironmentRepository,
    HistoryRepository,
    SavedRequestRepository,
)
from ui import shortcuts, theme
from ui.app import App


def create_workspace(data_dir: Path) -> Workspace:
    history = HistoryRepository(data_dir)
    environments = EnvironmentRepository(data_dir)
    library = LibraryState(SavedRequestRepository(data_dir), history)
    service = RequestService(
        client=HttpClient(),
        history=history,
        environments=environments,
    )
    workspace = Workspace(
        app=AppState(service, on_sent=library.refresh_history),
        library=library,
        environments=EnvironmentState(environments),
        dialogs=DialogState(),
    )
    library.refresh()
    workspace.environments.load()
    return workspace


def main(page: ft.Page) -> None:
    page.title = "API Tester"
    page.window.alignment = ft.Alignment.CENTER
    theme.apply(page)
    # La variable permite usar otra carpeta de datos, por ejemplo para pruebas
    data_dir = Path(os.environ.get("APITESTER_DATA_DIR") or DEFAULT_DATA_DIR)
    workspace = create_workspace(data_dir)
    shortcuts.bind(page, workspace)
    page.render(App, workspace)


if __name__ == "__main__":
    ft.run(main)
