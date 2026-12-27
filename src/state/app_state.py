"""La petición que se está editando y su respuesta."""

import asyncio
from collections.abc import Callable
from dataclasses import dataclass, field, replace

import flet as ft

from core.models import (
    Auth,
    Body,
    HttpMethod,
    RequestError,
    RequestSpec,
    ResponseData,
    SavedRequest,
)
from core.rows import RowsEdit
from services.request_service import RequestService
from storage.json_store import StorageError


@ft.observable
@dataclass(eq=False)
class AppState:
    service: RequestService
    on_sent: Callable[[], None] | None = None  # avisa de que cambió el historial
    spec: RequestSpec = field(default_factory=RequestSpec)
    saved_id: str = ""  # la petición guardada que se está editando
    # La petición tal como se abrió, guardó o envió: para saber si hay cambios
    baseline: RequestSpec = field(default_factory=RequestSpec)
    response: ResponseData | None = None
    error: str = ""
    warning: str = ""
    is_sending: bool = False

    @property
    def has_unsaved_changes(self) -> bool:
        return self.spec != self.baseline

    def load(
        self,
        spec: RequestSpec,
        saved_id: str = "",
    ) -> None:
        """Pone otra petición en el editor y quita la respuesta anterior."""
        self.spec = spec
        self.baseline = spec
        self.saved_id = saved_id
        self.response = None
        self.error = ""
        self.warning = ""

    def mark_saved(
        self,
        saved: SavedRequest,
    ) -> None:
        self.saved_id = saved.id
        self.baseline = saved.spec

    def set_method(
        self,
        method: HttpMethod,
    ) -> None:
        self.spec = replace(self.spec, method=method)

    def set_url(
        self,
        url: str,
    ) -> None:
        self.spec = replace(self.spec, url=url)

    # Los editores mandan "cómo cambiar" y no el valor ya armado: así un cambio
    # nunca pisa otro hecho antes de que la pantalla se repintara

    def edit_params(
        self,
        edit: RowsEdit,
    ) -> None:
        self.spec = replace(self.spec, params=edit(self.spec.params))

    def edit_headers(
        self,
        edit: RowsEdit,
    ) -> None:
        self.spec = replace(self.spec, headers=edit(self.spec.headers))

    def edit_auth(
        self,
        edit: Callable[[Auth], Auth],
    ) -> None:
        self.spec = replace(self.spec, auth=edit(self.spec.auth))

    def edit_body(
        self,
        edit: Callable[[Body], Body],
    ) -> None:
        self.spec = replace(self.spec, body=edit(self.spec.body))

    def set_timeout(
        self,
        timeout_seconds: float,
    ) -> None:
        self.spec = replace(self.spec, timeout_seconds=timeout_seconds)

    def set_verify_ssl(
        self,
        verify_ssl: bool,
    ) -> None:
        self.spec = replace(self.spec, verify_ssl=verify_ssl)

    async def send(self) -> None:
        """Envía en otro hilo para no congelar la ventana."""
        if self.is_sending:
            return
        self.is_sending = True
        self.response = None
        self.error = ""
        self.warning = ""
        sent = self.spec

        try:
            result = await asyncio.to_thread(self.service.send, sent)
        except (RequestError, StorageError) as error:
            self.error = error.message
        else:
            self.response = result.response
            self.warning = result.history_warning
            # Lo enviado queda en el historial, así que ya no se perdería. Una
            # petición guardada sigue con cambios hasta que se vuelve a guardar
            if not self.saved_id and not result.history_warning:
                self.baseline = sent
        finally:
            self.is_sending = False
            if self.on_sent:
                self.on_sent()
