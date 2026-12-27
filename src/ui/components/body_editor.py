from collections.abc import Callable
from dataclasses import replace
from typing import Final

import flet as ft

from core.models import Body, BodyType
from core.rows import RowsEdit
from ui.components.choice_selector import ChoiceSelector
from ui.components.json_editor import JsonEditor
from ui.components.key_value_editor import KeyValueEditor
from ui.components.text_editor import TextEditor
from ui.styles import BodyEditorStyle

BODY_TYPE_LABELS: Final = {
    BodyType.NONE: "Ninguno",
    BodyType.JSON: "JSON",
    BodyType.FORM: "Formulario",
    BodyType.TEXT: "Texto",
}


@ft.component
def BodyEditor(
    body: Body,
    on_edit: Callable[[Callable[[Body], Body]], None],
) -> ft.Control:
    """Tipo de body y su editor."""

    def change_text(text: str) -> None:
        on_edit(lambda current: replace(current, text=text))

    def change_type(body_type: BodyType) -> None:
        on_edit(lambda current: replace(current, type=body_type))

    def edit_form(edit: RowsEdit) -> None:
        on_edit(lambda current: replace(current, form=edit(current.form)))

    content: ft.Control
    match body.type:
        case BodyType.NONE:
            content = ft.Text(
                "Esta petición no lleva body.",
                style=BodyEditorStyle.EMPTY_TEXT,
            )
        case BodyType.JSON:
            content = JsonEditor(
                text=body.text,
                on_change=change_text,
            )
        case BodyType.TEXT:
            content = TextEditor(
                text=body.text,
                hint="Texto plano",
                on_change=change_text,
            )
        case BodyType.FORM:
            content = KeyValueEditor(
                rows=body.form,
                key_hint="campo",
                value_hint="valor",
                on_edit=edit_form,
            )

    return ft.Column(
        controls=[
            ChoiceSelector(
                labels=BODY_TYPE_LABELS,
                selected=body.type,
                on_change=change_type,
            ),
            content,
        ],
        spacing=BodyEditorStyle.SPACING,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        expand=True,
    )
