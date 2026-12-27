from collections.abc import Awaitable, Callable

import flet as ft

from ui.styles import SendButtonStyle


@ft.component
def SendButton(
    is_sending: bool,
    on_click: Callable[[], Awaitable[None]],
) -> ft.Control:
    """Se desactiva mientras hay un envío en curso."""
    return ft.FilledButton(
        content="Enviar",
        icon=SendButtonStyle.ICON,
        on_click=on_click,
        disabled=is_sending,
        height=SendButtonStyle.HEIGHT,
        style=SendButtonStyle.BUTTON,
    )
