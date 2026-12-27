from collections.abc import Callable

import flet as ft

from core.formatting import format_seconds, parse_seconds
from ui.hooks import use_text_field
from ui.styles import TimeoutInputStyle


@ft.component
def TimeoutInput(
    seconds: float,
    on_change: Callable[[float], None],
) -> ft.Control:
    """Segundos de espera; solo cambia la petición si el número es válido."""
    # Lo escrito se guarda aparte para permitir estados a medias como "" o "0."
    draft, set_draft = ft.use_state(format_seconds(seconds))

    def sync() -> None:
        if parse_seconds(draft) != seconds:
            set_draft(format_seconds(seconds))

    ft.use_effect(sync, [seconds])

    def type_seconds(typed: str) -> None:
        set_draft(typed)
        if (value := parse_seconds(typed)) is not None:
            on_change(value)

    field = use_text_field(
        value=draft,
        on_type=type_seconds,
        build=lambda change: ft.TextField(
            label="Timeout (segundos)",
            value=draft,
            on_change=change,
            input_filter=ft.InputFilter(regex_string=r"^\d{0,6}(\.\d{0,3})?$"),
            keyboard_type=ft.KeyboardType.NUMBER,
            width=TimeoutInputStyle.WIDTH,
            dense=True,
            border=TimeoutInputStyle.BORDER,
            text_style=TimeoutInputStyle.TEXT,
        ),
    )

    # El aviso va fuera del campo para no tener que recrearlo mientras se escribe
    controls: list[ft.Control] = [field]
    if parse_seconds(draft) is None:
        controls.append(
            ft.Text(
                f"Escribe más de 0. Se usarán {format_seconds(seconds)} s.",
                style=TimeoutInputStyle.ERROR_TEXT,
            )
        )

    return ft.Column(
        controls=controls,
        spacing=TimeoutInputStyle.SPACING,
        tight=True,
    )
