"""Acceso a las peticiones guardadas, el historial y los entornos."""

import threading
from collections.abc import Callable
from dataclasses import replace
from pathlib import Path
from typing import Any
from uuid import uuid4

from core.models import EnvironmentSet, HistoryEntry, RequestSpec, SavedRequest
from storage.json_store import JsonStore, StorageError
from storage.serialization import (
    environment_set_from_dict,
    environment_set_to_dict,
    history_entry_from_dict,
    history_entry_to_dict,
    saved_request_from_dict,
    saved_request_to_dict,
)

DEFAULT_DATA_DIR = Path.home() / ".apitester"


class SavedRequestRepository:
    def __init__(
        self,
        data_dir: Path,
    ) -> None:
        self._store = JsonStore(data_dir / "saved_requests.json")
        self._lock = threading.Lock()

    def list_all(self) -> tuple[SavedRequest, ...]:
        return _load(
            self._store,
            lambda data: tuple(saved_request_from_dict(item) for item in data),
            default=(),
        )

    def create(
        self,
        name: str,
        spec: RequestSpec,
    ) -> SavedRequest:
        saved = SavedRequest(id=uuid4().hex, name=_clean_name(name), spec=spec)
        with self._lock:
            self._write((*self.list_all(), saved))
        return saved

    def update(
        self,
        saved: SavedRequest,
    ) -> SavedRequest:
        updated = replace(saved, name=_clean_name(saved.name))
        with self._lock:
            current = self.list_all()
            if all(item.id != updated.id for item in current):
                raise StorageError("Esa petición guardada ya no existe.")
            self._write(
                tuple(updated if item.id == updated.id else item for item in current)
            )
        return updated

    def delete(
        self,
        request_id: str,
    ) -> None:
        with self._lock:
            self._write(
                tuple(item for item in self.list_all() if item.id != request_id)
            )

    def _write(
        self,
        items: tuple[SavedRequest, ...],
    ) -> None:
        self._store.write([saved_request_to_dict(item) for item in items])


class HistoryRepository:
    """Los últimos envíos, del más reciente al más antiguo."""

    def __init__(
        self,
        data_dir: Path,
        limit: int = 100,
    ) -> None:
        self._store = JsonStore(data_dir / "history.json")
        self._limit = limit
        self._lock = threading.Lock()  # se escribe desde el hilo del envío

    def list_all(self) -> tuple[HistoryEntry, ...]:
        return _load(
            self._store,
            lambda data: tuple(history_entry_from_dict(item) for item in data),
            default=(),
        )

    def add(
        self,
        entry: HistoryEntry,
    ) -> None:
        with self._lock:
            entries = (entry, *self.list_all())[: self._limit]
            self._store.write([history_entry_to_dict(item) for item in entries])

    def clear(self) -> None:
        """No lee el archivo, así que también sirve si está dañado."""
        with self._lock:
            self._store.write([])


class EnvironmentRepository:
    def __init__(
        self,
        data_dir: Path,
    ) -> None:
        self._store = JsonStore(data_dir / "environments.json")

    def load(self) -> EnvironmentSet:
        return _load(self._store, environment_set_from_dict, default=EnvironmentSet())

    def save(
        self,
        environments: EnvironmentSet,
    ) -> None:
        names = [environment.name for environment in environments.environments]
        if any(not name.strip() for name in names):
            raise StorageError("Todos los entornos necesitan un nombre.")
        if len(set(names)) != len(names):
            raise StorageError("Hay dos entornos con el mismo nombre.")
        if environments.active and environments.active not in names:
            raise StorageError(f"No existe el entorno «{environments.active}».")
        self._store.write(environment_set_to_dict(environments))


def _load[Model](
    store: JsonStore,
    parse: Callable[[Any], Model],
    default: Model,
) -> Model:
    data = store.read()
    if data is None:
        return default
    try:
        return parse(data)
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        raise StorageError(
            f"{store.path} tiene un formato inesperado. Revísalo o muévelo."
        ) from error


def _clean_name(name: str) -> str:
    if not (cleaned := name.strip()):
        raise StorageError("Ponle un nombre a la petición.")
    return cleaned
