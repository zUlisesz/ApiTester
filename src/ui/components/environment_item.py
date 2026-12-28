from collections.abc import Callable

import flet as ft

from ui.styles import EnvironmentItemStyle


@ft.component
def EnvironmentItem(
    name: str,
    selected: bool,
    on_click: Callable[[], None],
) -> ft.Control:
    """Un entorno en la lista del editor."""
    return ft.Container(
        content=ft.Text(
            name or "(sin nombre)",
            style=EnvironmentItemStyle.TEXT,
            max_lines=1,
            overflow=ft.TextOverflow.ELLIPSIS,
        ),
        padding=EnvironmentItemStyle.PADDING,
        border_radius=EnvironmentItemStyle.RADIUS,
        bgcolor=EnvironmentItemStyle.SELECTED_BGCOLOR if selected else None,
        ink=True,
        on_click=on_click,
    )
