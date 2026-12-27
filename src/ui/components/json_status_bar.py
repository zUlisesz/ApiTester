from collections.abc import Callable

import flet as ft

from ui.styles import JsonStatusBarStyle


@ft.component
def JsonStatusBar(
    text: str,
    error: str | None,
    on_format: Callable[[], None],
) -> ft.Control:
    """Dice si el JSON es válido y ofrece formatearlo."""
    is_empty = not text.strip()

    if is_empty:
        message = "Sin body: escribe un JSON."
        icon, color = JsonStatusBarStyle.EMPTY_ICON, JsonStatusBarStyle.EMPTY_COLOR
    elif error:
        message = f"JSON no válido ({error})"
        icon, color = JsonStatusBarStyle.ERROR_ICON, JsonStatusBarStyle.ERROR_COLOR
    else:
        message = "JSON válido"
        icon, color = JsonStatusBarStyle.VALID_ICON, JsonStatusBarStyle.VALID_COLOR

    return ft.Row(
        controls=[
            ft.Icon(
                icon,
                size=JsonStatusBarStyle.ICON_SIZE,
                color=color,
            ),
            ft.Text(
                message,
                style=JsonStatusBarStyle.TEXT,
                color=color,
                max_lines=1,
                overflow=ft.TextOverflow.ELLIPSIS,
                tooltip=message,
                expand=True,
            ),
            ft.TextButton(
                content="Formatear",
                icon=JsonStatusBarStyle.FORMAT_ICON,
                on_click=on_format,
                disabled=is_empty or error is not None,
            ),
        ],
        spacing=JsonStatusBarStyle.SPACING,
    )
