import flet as ft

from core.models import HttpMethod
from ui.styles import MethodBadgeStyle


@ft.component
def MethodBadge(method: HttpMethod) -> ft.Control:
    """El método en su color, para las listas."""
    # El ancho fijo alinea las rutas; la etiqueta solo ocupa lo que mide su texto
    return ft.Row(
        controls=[
            ft.Container(
                content=ft.Text(
                    method.value,
                    style=MethodBadgeStyle.text(method),
                    no_wrap=True,
                ),
                bgcolor=MethodBadgeStyle.tint(method),
                padding=MethodBadgeStyle.PADDING,
                border_radius=MethodBadgeStyle.RADIUS,
            )
        ],
        width=MethodBadgeStyle.WIDTH,
    )
