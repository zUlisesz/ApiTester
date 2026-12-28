import flet as ft

from core.models import HttpMethod
from ui.styles import MethodBadgeStyle


@ft.component
def MethodBadge(method: HttpMethod) -> ft.Control:
    """El método en su color, para las listas."""
    return ft.Text(
        method.value,
        style=MethodBadgeStyle.text(method),
        width=MethodBadgeStyle.WIDTH,
        no_wrap=True,
    )
