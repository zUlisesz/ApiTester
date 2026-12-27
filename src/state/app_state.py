"""Lo que la interfaz muestra y las acciones que lo cambian."""

import asyncio
from dataclasses import dataclass, field, replace

import flet as ft

from core.models import HttpMethod, RequestError, RequestSpec, ResponseData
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
