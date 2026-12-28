from collections.abc import Callable

import flet as ft

from ui.styles import SaveButtonStyle


@ft.component
def SaveButton(on_click: Callable[[], None]) -> ft.Control:
    """Abre el diálogo para guardar la petición."""
    return ft.IconButton(
        icon=SaveButtonStyle.ICON,
        on_click=on_click,
        tooltip="Guardar petición",
    )
