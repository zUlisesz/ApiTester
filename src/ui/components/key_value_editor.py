from collections.abc import Callable
from functools import partial

import flet as ft

from core.models import KeyValue
from core.rows import RowEdit, Rows, RowsEdit, edit_row, remove_row
from ui.components.key_value_row import KeyValueRow
from ui.styles import KeyValueEditorStyle


@ft.component
def KeyValueEditor(
    rows: Rows,
    key_hint: str,
    value_hint: str,
    on_edit: Callable[[RowsEdit], None],
) -> ft.Control:
    """Lista de filas con una en blanco al final para añadir la siguiente."""

    def edit_at(
        index: int,
        edit: RowEdit,
    ) -> None:
        on_edit(lambda current: edit_row(current, index, edit))

    def delete_at(index: int) -> None:
        on_edit(lambda current: remove_row(current, index))

    return ft.Column(
        controls=[
            KeyValueRow(
                row=row,
                is_new=index == len(rows),
                key_hint=key_hint,
                value_hint=value_hint,
                on_edit=partial(edit_at, index),
                on_delete=partial(delete_at, index),
            )
            for index, row in enumerate((*rows, KeyValue()))
        ],
        spacing=KeyValueEditorStyle.SPACING,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
