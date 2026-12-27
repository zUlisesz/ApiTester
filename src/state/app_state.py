"""Lo que la interfaz muestra y las acciones que lo cambian."""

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
)
from core.rows import RowsEdit
from services.request_service import RequestService
from storage.json_store import StorageError


@ft.observable
@dataclass(eq=False)
class AppState:
    service: RequestService
    spec: RequestSpec = field(default_factory=RequestSpec)
    response: ResponseData | None = None
    error: str = ""
    warning: str = ""
    is_sending: bool = False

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

        try:
            result = await asyncio.to_thread(self.service.send, self.spec)
        except (RequestError, StorageError) as error:
            self.error = error.message
        else:
            self.response = result.response
            self.warning = result.history_warning
        finally:
            self.is_sending = False
