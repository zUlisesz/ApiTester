from collections.abc import Callable

import flet as ft

from ui.components.form_input import FormInput
from ui.styles import SaveDialogStyle


def save_dialog(
    name: str,
    error: str,
    can_update: bool,
    on_name_change: Callable[[str], None],
    on_save: Callable[[], None],
    on_save_as_new: Callable[[], None],
    on_cancel: Callable[[], None],
) -> ft.AlertDialog:
    """Pide el nombre; si la petición ya estaba guardada, deja duplicarla."""
    fields: list[ft.Control] = [
        FormInput(
            label="Nombre",
            value=name,
            on_change=on_name_change,
            hint="Listar usuarios",
            autofocus=True,
            on_submit=on_save,
        )
    ]
    if error:
        fields.append(ft.Text(error, style=SaveDialogStyle.ERROR_TEXT))

    actions: list[ft.Control] = [
        ft.TextButton(
            content="Cancelar",
            on_click=on_cancel,
            style=SaveDialogStyle.BUTTON,
        )
    ]
    if can_update:
        actions.append(
            ft.TextButton(
                content="Guardar como nueva",
                on_click=on_save_as_new,
                style=SaveDialogStyle.BUTTON,
            )
        )
    actions.append(
        ft.FilledButton(
            content="Guardar cambios" if can_update else "Guardar",
            on_click=on_save,
            style=SaveDialogStyle.BUTTON,
        )
    )

    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Guardar petición"),
        content=ft.Column(
            controls=fields,
            width=SaveDialogStyle.WIDTH,
            spacing=SaveDialogStyle.SPACING,
            tight=True,
        ),
        actions=actions,
        on_dismiss=on_cancel,
    )
