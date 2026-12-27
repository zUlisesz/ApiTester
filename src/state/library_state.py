"""Las peticiones guardadas y el historial."""

from dataclasses import dataclass

import flet as ft

from core.models import HistoryEntry, RequestSpec, SavedRequest
from storage.json_store import StorageError
from storage.repositories import HistoryRepository, SavedRequestRepository


@ft.observable
@dataclass(eq=False)
class LibraryState:
    saved_repository: SavedRequestRepository
    history_repository: HistoryRepository
    saved: tuple[SavedRequest, ...] = ()
    history: tuple[HistoryEntry, ...] = ()
    saved_error: str = ""
    history_error: str = ""

    def refresh(self) -> None:
        self.refresh_saved()
        self.refresh_history()

    def refresh_saved(self) -> None:
        try:
            saved = self.saved_repository.list_all()
        except StorageError as error:
            self.saved, self.saved_error = (), error.message
        else:
            self.saved = tuple(sorted(saved, key=lambda item: item.name.casefold()))
            self.saved_error = ""

    def refresh_history(self) -> None:
        try:
            history = self.history_repository.list_all()
        except StorageError as error:
            self.history, self.history_error = (), error.message
        else:
            self.history, self.history_error = history, ""

    def find(
        self,
        request_id: str,
    ) -> SavedRequest | None:
        return next((item for item in self.saved if item.id == request_id), None)

    def create(
        self,
        name: str,
        spec: RequestSpec,
    ) -> SavedRequest:
        """Lanza StorageError si no puede guardar."""
        saved = self.saved_repository.create(name, spec)
        self.refresh_saved()
        return saved

    def update(
        self,
        saved: SavedRequest,
    ) -> SavedRequest:
        """Lanza StorageError si no puede guardar."""
        updated = self.saved_repository.update(saved)
        self.refresh_saved()
        return updated

    def delete(
        self,
        request_id: str,
    ) -> None:
        try:
            self.saved_repository.delete(request_id)
        except StorageError as error:
            self.saved_error = error.message
        else:
            self.refresh_saved()

    def clear_history(self) -> None:
        try:
            self.history_repository.clear()
        except StorageError as error:
            self.history_error = error.message
        else:
            self.refresh_history()
