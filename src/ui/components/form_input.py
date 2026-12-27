from collections.abc import Callable

import flet as ft

from ui.hooks import use_text_field
from ui.styles import FormInputStyle


@ft.component
def FormInput(
    label: str,
    value: str,
    on_change: Callable[[str], None],
    hint: str = "",
    secret: bool = False,
    autofocus: bool = False,
    on_submit: Callable[[], None] | None = None,
) -> ft.Control:
    """Campo con etiqueta; si es secreto se oculta y se puede revelar."""
    return use_text_field(
        value=value,
        on_type=on_change,
        build=lambda change: ft.TextField(
            label=label,
            value=value,
            hint_text=hint,
            on_change=change,
            on_submit=on_submit,
            autofocus=autofocus,
            password=secret,
            can_reveal_password=secret,
            autocorrect=False,
            enable_suggestions=False,
            dense=True,
            border=FormInputStyle.BORDER,
            text_style=FormInputStyle.TEXT,
        ),
        look=[label, hint, secret],
    )
