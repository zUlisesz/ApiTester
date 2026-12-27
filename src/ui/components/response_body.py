from typing import Final

import flet as ft

from core.formatting import format_body
from core.models import ResponseData
from ui.components.feedback import Notice
from ui.styles import ResponseBodyStyle

MAX_VISIBLE_CHARS: Final = 100_000  # pintar mucho más texto congela la ventana


@ft.component
def ResponseBody(response: ResponseData) -> ft.Control:
    """Cuerpo de la respuesta, seleccionable y con el JSON indentado."""
    body = ft.use_memo(lambda: format_body(response), [response])

    controls: list[ft.Control] = []
    if len(body) > MAX_VISIBLE_CHARS:
        controls.append(
            Notice(f"Solo se muestran los primeros {MAX_VISIBLE_CHARS:,} caracteres.")
        )
    controls.append(
        ft.Text(
            body[:MAX_VISIBLE_CHARS] or "(sin contenido)",
            style=ResponseBodyStyle.TEXT,
            selectable=True,
        )
    )

    return ft.Column(
        controls=controls,
        spacing=ResponseBodyStyle.SPACING,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
