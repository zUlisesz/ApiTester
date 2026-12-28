from collections.abc import Callable

import flet as ft

from ui.styles import NewRequestButtonStyle


@ft.component
def NewRequestButton(
    disabled: bool,
    on_click: Callable[[], None],
) -> ft.Control:
    """Deja el editor en blanco."""
    return ft.OutlinedButton(
        content="Nueva petición",
        icon=NewRequestButtonStyle.ICON,
        on_click=on_click,
        disabled=disabled,
        style=NewRequestButtonStyle.BUTTON,
    )
