from collections.abc import Awaitable, Callable

import flet as ft

from core.models import HttpMethod
from ui.components.method_selector import MethodSelector
from ui.components.save_button import SaveButton
from ui.components.send_button import SendButton
from ui.components.url_input import UrlInput
from ui.styles import RequestBarStyle


@ft.component
def RequestBar(
    method: HttpMethod,
    url: str,
    is_sending: bool,
    on_method_change: Callable[[HttpMethod], None],
    on_url_change: Callable[[str], None],
    on_send: Callable[[], Awaitable[None]],
    on_save: Callable[[], None],
) -> ft.Control:
    """Método, URL, guardar y enviar en una fila."""
    return ft.Row(
        controls=[
            MethodSelector(
                method=method,
                on_change=on_method_change,
            ),
            UrlInput(
                url=url,
                on_change=on_url_change,
                on_submit=on_send,
            ),
            SaveButton(on_click=on_save),
            SendButton(
                is_sending=is_sending,
                on_click=on_send,
            ),
        ],
        spacing=RequestBarStyle.SPACING,
    )
