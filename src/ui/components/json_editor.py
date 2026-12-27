from collections.abc import Callable

import flet as ft

from core.json_template import check_json_template, format_json_template
from ui.components.json_status_bar import JsonStatusBar
from ui.components.text_editor import TextEditor
from ui.styles import JsonEditorStyle


@ft.component
def JsonEditor(
    text: str,
    on_change: Callable[[str], None],
) -> ft.Control:
    """Editor de JSON que valida mientras escribes y admite {{variables}}."""
    error = ft.use_memo(lambda: check_json_template(text), [text])

    def format_text() -> None:
        on_change(format_json_template(text))

    return ft.Column(
        controls=[
            TextEditor(
                text=text,
                hint='{"name": "Ana"}',
                on_change=on_change,
            ),
            JsonStatusBar(
                text=text,
                error=error,
                on_format=format_text,
            ),
        ],
        spacing=JsonEditorStyle.SPACING,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        expand=True,
    )
