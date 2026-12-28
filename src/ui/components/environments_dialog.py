from collections.abc import Callable

import flet as ft

from core.models import Environment
from core.rows import RowsEdit
from ui.components.environments_editor import EnvironmentsEditor
from ui.styles import EnvironmentsDialogStyle


def environments_dialog(
    environments: tuple[Environment, ...],
    editing: int,
    error: str,
    on_edit_index: Callable[[int], None],
    on_add: Callable[[], None],
    on_remove: Callable[[], None],
    on_rename: Callable[[str], None],
    on_variables_edit: Callable[[RowsEdit], None],
    on_save: Callable[[], None],
    on_cancel: Callable[[], None],
) -> ft.AlertDialog:
    """Editor de entornos: nada se guarda hasta pulsar Guardar."""
    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Entornos"),
        content=EnvironmentsEditor(
            environments=environments,
            editing=editing,
            error=error,
            on_edit_index=on_edit_index,
            on_add=on_add,
            on_remove=on_remove,
            on_rename=on_rename,
            on_variables_edit=on_variables_edit,
        ),
        actions=[
            ft.TextButton(
                content="Cancelar",
                on_click=on_cancel,
                style=EnvironmentsDialogStyle.BUTTON,
            ),
            ft.FilledButton(
                content="Guardar",
                on_click=on_save,
                style=EnvironmentsDialogStyle.BUTTON,
            ),
        ],
        on_dismiss=on_cancel,
    )
