from collections.abc import Callable

import flet as ft

from ui.hooks import use_text_field
from ui.styles import TextEditorStyle


@ft.component
def TextEditor(
    text: str,
    hint: str,
    on_change: Callable[[str], None],
) -> ft.Control:
    """Campo de varias líneas que ocupa todo el alto disponible."""
    return use_text_field(
        value=text,
        on_type=on_change,
        build=lambda change: ft.TextField(
            value=text,
            hint_text=hint,
            on_change=change,
            multiline=True,
            fit_parent_size=True,
            autocorrect=False,
            enable_suggestions=False,
            smart_dashes_type=False,
            smart_quotes_type=False,
            text_vertical_align=ft.VerticalAlignment.START,
            expand=True,
            border=TextEditorStyle.BORDER,
            text_style=TextEditorStyle.TEXT,
        ),
        look=[hint],
    )
