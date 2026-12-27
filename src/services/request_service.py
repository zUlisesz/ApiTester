"""Envía una petición usando el entorno activo y la anota en el historial."""

from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import uuid4

from core.http_client import HttpClient
from core.models import (
    ErrorKind,
    HistoryEntry,
    RequestError,
    RequestSpec,
    ResponseData,
)
from core.variables import resolve_variables
from storage.json_store import StorageError
from storage.repositories import EnvironmentRepository, HistoryRepository

# Los demás errores se detectan antes de enviar y no van al historial
_SENT_ERRORS = frozenset(
    {ErrorKind.TIMEOUT, ErrorKind.SSL, ErrorKind.CONNECTION, ErrorKind.UNKNOWN}
)


@dataclass(frozen=True, slots=True)
class SendResult:
    response: ResponseData
    history_warning: str = ""  # hubo respuesta, pero no se pudo anotar


class RequestService:
    def __init__(
        self,
        client: HttpClient,
        history: HistoryRepository,
        environments: EnvironmentRepository,
    ) -> None:
        self._client = client
        self._history = history
        self._environments = environments

    def send(
        self,
        spec: RequestSpec,
    ) -> SendResult:
        """Bloquea hasta la respuesta: la UI debe llamarlo desde otro hilo.

        Lanza RequestError, o StorageError si no puede leer los entornos.
        """
        variables = self._environments.load().active_variables()
        resolved = resolve_variables(spec, variables)

        try:
            response = self._client.send(resolved)
        except RequestError as error:
            if error.kind in _SENT_ERRORS:
                # Solo el tipo: el mensaje puede llevar tokens ya sustituidos
                self._record(spec, error_kind=error.kind)
            raise

        warning = self._record(
            spec,
            status_code=response.status_code,
            elapsed_ms=response.elapsed_ms,
        )
        return SendResult(response, history_warning=warning)

    def _record(
        self,
        spec: RequestSpec,
        status_code: int | None = None,
        elapsed_ms: float | None = None,
        error_kind: ErrorKind | None = None,
    ) -> str:
        """Devuelve el aviso si no pudo guardar, o "" si todo fue bien."""
        entry = HistoryEntry(
            id=uuid4().hex,
            sent_at=datetime.now(UTC),
            spec=spec,
            status_code=status_code,
            elapsed_ms=elapsed_ms,
            error_kind=error_kind,
        )
        try:
            self._history.add(entry)
        except StorageError as error:
            return error.message
        return ""
