from collections.abc import Awaitable, Callable

import flet as ft

from ui.styles import UrlInputStyle


@ft.component
def UrlInput(
    url: str,
    on_change: Callable[[str], None],
    on_submit: Callable[[], Awaitable[None]],
) -> ft.Control:
    """Campo de la URL; Enter envía la petición."""

    def change(event: ft.Event[ft.TextField]) -> None:
        on_change(event.control.value)

    return ft.TextField(
        value=url,
        hint_text="localhost:8000/users",
        on_change=change,
        on_submit=on_submit,
        autofocus=True,
        autocorrect=False,
        enable_suggestions=False,
        expand=True,
        border=UrlInputStyle.BORDER,
        text_style=UrlInputStyle.TEXT,
    )
