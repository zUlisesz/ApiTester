import flet as ft

from core.formatting import format_elapsed, format_size
from core.models import ResponseData
from ui.components.copy_button import CopyButton
from ui.styles import ResponseStatusBarStyle


@ft.component
def ResponseStatusBar(response: ResponseData) -> ft.Control:
    """Código de estado, tiempo, tamaño y copiar."""
    metrics = ft.Row(
        controls=[
            ft.Container(
                content=ft.Text(
                    f"{response.status_code} {response.reason}",
                    style=ResponseStatusBarStyle.BADGE_TEXT,
                ),
                bgcolor=ResponseStatusBarStyle.badge_color(response.status_code),
                padding=ResponseStatusBarStyle.BADGE_PADDING,
                border_radius=ResponseStatusBarStyle.BADGE_RADIUS,
            ),
            ft.Text(
                format_elapsed(response.elapsed_ms),
                style=ResponseStatusBarStyle.METRIC_TEXT,
            ),
            ft.Text(
                format_size(response.size_bytes),
                style=ResponseStatusBarStyle.METRIC_TEXT,
            ),
        ],
        spacing=ResponseStatusBarStyle.SPACING,
    )

    return ft.Row(
        controls=[metrics, CopyButton(response)],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )
