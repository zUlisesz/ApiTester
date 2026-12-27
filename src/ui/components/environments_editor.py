from collections.abc import Callable
from functools import partial

import flet as ft

from core.models import Environment
from core.rows import RowsEdit
from ui.components.environment_item import EnvironmentItem
from ui.components.feedback import Hint
from ui.components.form_input import FormInput
from ui.components.key_value_editor import KeyValueEditor
from ui.styles import EnvironmentsEditorStyle


@ft.component
def EnvironmentsEditor(
    environments: tuple[Environment, ...],
    editing: int,
    error: str,
    on_edit_index: Callable[[int], None],
    on_add: Callable[[], None],
    on_remove: Callable[[], None],
    on_rename: Callable[[str], None],
    on_variables_edit: Callable[[RowsEdit], None],
) -> ft.Control:
    """A la izquierda los entornos; a la derecha, el elegido y sus variables."""
    names = ft.Column(
        controls=[
            ft.ListView(
                controls=[
                    EnvironmentItem(
                        name=environment.name,
                        selected=index == editing,
                        on_click=partial(on_edit_index, index),
                    )
                    for index, environment in enumerate(environments)
                ],
                expand=True,
            ),
            ft.TextButton(
                content="Nuevo entorno",
                icon=EnvironmentsEditorStyle.ADD_ICON,
                on_click=on_add,
            ),
        ],
        width=EnvironmentsEditorStyle.LIST_WIDTH,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )

    detail: ft.Control
    if environments:
        environment = environments[editing]
        detail = ft.Column(
            controls=[
                FormInput(
                    label="Nombre",
                    value=environment.name,
                    on_change=on_rename,
                ),
                Hint("Usa {{variable}} en la URL, params, headers, auth o body."),
                KeyValueEditor(
                    rows=environment.variables,
                    key_hint="variable",
                    value_hint="valor",
                    on_edit=on_variables_edit,
                ),
                ft.TextButton(
                    content="Eliminar entorno",
                    icon=EnvironmentsEditorStyle.DELETE_ICON,
                    on_click=on_remove,
                ),
            ],
            spacing=EnvironmentsEditorStyle.SPACING,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            expand=True,
        )
    else:
        detail = ft.Container(
            content=Hint("Crea un entorno para guardar variables como base_url."),
            expand=True,
        )

    content: list[ft.Control] = [
        ft.Row(
            controls=[
                names,
                ft.VerticalDivider(width=EnvironmentsEditorStyle.DIVIDER_WIDTH),
                detail,
            ],
            vertical_alignment=ft.CrossAxisAlignment.STRETCH,
            expand=True,
        )
    ]
    if error:
        content.append(ft.Text(error, style=EnvironmentsEditorStyle.ERROR_TEXT))

    return ft.Container(
        content=ft.Column(
            controls=content,
            spacing=EnvironmentsEditorStyle.SPACING,
        ),
        width=EnvironmentsEditorStyle.WIDTH,
        height=EnvironmentsEditorStyle.HEIGHT,
    )
