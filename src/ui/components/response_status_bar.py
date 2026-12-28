import flet as ft

from core.formatting import format_elapsed, format_size
from core.models import ResponseData
from ui.components.copy_button import CopyButton
from ui.styles import ResponseStatusBarStyle


@ft.component
def ResponseStatusBar(response: ResponseData) -> ft.Control:
    """Código de estado, motivo, tiempo, tamaño y copiar."""
    metrics = ft.Row(
        controls=[
            ft.Text(
                str(response.status_code),
                style=ResponseStatusBarStyle.code_text(response.status_code),
            ),
            # Algunos servidores mandan motivos largos
            ft.Text(
                response.reason,
                style=ResponseStatusBarStyle.REASON_TEXT,
                max_lines=1,
                overflow=ft.TextOverflow.ELLIPSIS,
                expand=True,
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
        expand=True,
    )

    return ft.Row(
        controls=[metrics, CopyButton(response)],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )
