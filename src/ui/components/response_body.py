from typing import Final

import flet as ft

from core.formatting import format_body, is_json
from core.json_tokens import tokenize_json
from core.models import ResponseData
from ui.components.feedback import Notice
from ui.styles import ResponseBodyStyle

MAX_VISIBLE_CHARS: Final = 100_000  # pintar mucho más texto congela la ventana
MAX_COLORED_CHARS: Final = 20_000  # cada trozo con color es un control más


@ft.component
def ResponseBody(response: ResponseData) -> ft.Control:
    """Cuerpo de la respuesta, seleccionable y con el JSON indentado."""
    body = ft.use_memo(lambda: format_body(response), [response])

    visible = body[:MAX_VISIBLE_CHARS]
    text = ft.use_memo(lambda: _build_text(visible, is_json(response)), [response])

    controls: list[ft.Control] = []
    if len(body) > MAX_VISIBLE_CHARS:
        controls.append(
            Notice(f"Solo se muestran los primeros {MAX_VISIBLE_CHARS:,} caracteres.")
        )
    controls.append(text)

    return ft.Column(
        controls=controls,
        spacing=ResponseBodyStyle.SPACING,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )


def _build_text(
    text: str,
    is_json_text: bool,
) -> ft.Text:
    if not is_json_text or len(text) > MAX_COLORED_CHARS:
        return ft.Text(
            text or "(sin contenido)",
            style=ResponseBodyStyle.TEXT,
            selectable=True,
        )
    return ft.Text(
        spans=[
            ft.TextSpan(chunk, style=ResponseBodyStyle.TOKENS[kind])
            for kind, chunk in tokenize_json(text)
        ],
        style=ResponseBodyStyle.TEXT,
        selectable=True,
    )
