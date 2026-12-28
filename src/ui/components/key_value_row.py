from collections.abc import Callable
from dataclasses import replace

import flet as ft

from core.models import KeyValue
from core.rows import RowEdit
from ui.hooks import use_text_field
from ui.styles import KeyValueRowStyle


@ft.component
def KeyValueRow(
    row: KeyValue,
    is_new: bool,
    key_hint: str,
    value_hint: str,
    on_edit: Callable[[RowEdit], None],
    on_delete: Callable[[], None],
) -> ft.Control:
    """Activar, clave, valor y eliminar.

    La fila nueva tiene los mismos controles, desactivados, para que el campo
    donde se escribe no pierda el foco cuando pasa a ser una fila normal.
    """

    def toggle(event: ft.Event[ft.Checkbox]) -> None:
        enabled = bool(event.control.value)
        on_edit(lambda current: replace(current, enabled=enabled))

    key_field = use_text_field(
        value=row.key,
        on_type=lambda key: on_edit(lambda current: replace(current, key=key)),
        build=lambda change: ft.TextField(
            value=row.key,
            hint_text=key_hint,
            on_change=change,
            autocorrect=False,
            enable_suggestions=False,
            expand=KeyValueRowStyle.KEY_EXPAND,
            dense=True,
            border=KeyValueRowStyle.BORDER,
            text_style=KeyValueRowStyle.key_text(row.enabled),
        ),
        look=[key_hint, row.enabled],
    )
    value_field = use_text_field(
        value=row.value,
        on_type=lambda value: on_edit(lambda current: replace(current, value=value)),
        build=lambda change: ft.TextField(
            value=row.value,
            hint_text=value_hint,
            on_change=change,
            autocorrect=False,
            enable_suggestions=False,
            expand=KeyValueRowStyle.VALUE_EXPAND,
            dense=True,
            border=KeyValueRowStyle.BORDER,
            text_style=KeyValueRowStyle.value_text(row.enabled),
        ),
        look=[value_hint, row.enabled],
    )

    return ft.Row(
        controls=[
            ft.Checkbox(
                value=row.enabled,
                on_change=toggle,
                disabled=is_new,
                tooltip="Enviar esta fila",
            ),
            key_field,
            value_field,
            ft.IconButton(
                icon=KeyValueRowStyle.DELETE_ICON,
                on_click=on_delete,
                disabled=is_new,
                tooltip="Eliminar fila",
            ),
        ],
        spacing=KeyValueRowStyle.SPACING,
    )
