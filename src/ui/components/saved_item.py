from collections.abc import Callable

import flet as ft

from core.models import SavedRequest
from ui.components.method_badge import MethodBadge
from ui.styles import SavedItemStyle


@ft.component
def SavedItem(
    saved: SavedRequest,
    selected: bool,
    on_open: Callable[[], None],
    on_delete: Callable[[], None],
) -> ft.Control:
    """Una petición guardada: método, nombre y eliminar."""
    return ft.Container(
        content=ft.Row(
            controls=[
                MethodBadge(saved.spec.method),
                ft.Text(
                    saved.name,
                    style=SavedItemStyle.NAME_TEXT,
                    max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS,
                    expand=True,
                ),
                ft.IconButton(
                    icon=SavedItemStyle.DELETE_ICON,
                    icon_size=SavedItemStyle.DELETE_ICON_SIZE,
                    on_click=on_delete,
                    tooltip="Eliminar",
                ),
            ],
            spacing=SavedItemStyle.SPACING,
        ),
        padding=SavedItemStyle.PADDING,
        border_radius=SavedItemStyle.RADIUS,
        bgcolor=SavedItemStyle.SELECTED_BGCOLOR if selected else None,
        ink=True,
        on_click=on_open,
    )
