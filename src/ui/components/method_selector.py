from collections.abc import Callable

import flet as ft

from core.models import HttpMethod
from ui.styles import MethodSelectorStyle


@ft.component
def MethodSelector(
    method: HttpMethod,
    on_change: Callable[[HttpMethod], None],
) -> ft.Control:
    """Desplegable con los métodos HTTP."""

    def select(event: ft.Event[ft.Dropdown]) -> None:
        if event.control.value:
            on_change(HttpMethod(event.control.value))

    return ft.Dropdown(
        value=method.value,
        options=[
            ft.DropdownOption(key=option.value, text=option.value)
            for option in HttpMethod
        ],
        on_select=select,
        width=MethodSelectorStyle.WIDTH,
        border=MethodSelectorStyle.BORDER,
        filled=True,
        fill_color=MethodSelectorStyle.tint(method),
        text_style=MethodSelectorStyle.text(method),
    )
