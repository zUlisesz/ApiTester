"""Punto de entrada: crea las dependencias y monta la interfaz."""

import flet as ft

from core.http_client import HttpClient
from services.request_service import RequestService
from state.app_state import AppState
from storage.repositories import (
    DEFAULT_DATA_DIR,
    EnvironmentRepository,
    HistoryRepository,
)
from ui import theme
from ui.app import App


def create_state() -> AppState:
    service = RequestService(
        client=HttpClient(),
        history=HistoryRepository(DEFAULT_DATA_DIR),
        environments=EnvironmentRepository(DEFAULT_DATA_DIR),
    )
    return AppState(service)


def main(page: ft.Page) -> None:
    page.title = "API Tester"
    theme.apply(page)
    page.render(App, create_state())


if __name__ == "__main__":
    ft.run(main)
