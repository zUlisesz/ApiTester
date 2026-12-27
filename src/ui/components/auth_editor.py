from collections.abc import Callable
from dataclasses import replace
from typing import Final

import flet as ft

from core.models import ApiKeyLocation, Auth, AuthType
from ui.components.choice_selector import ChoiceSelector
from ui.components.form_input import FormInput
from ui.styles import AuthEditorStyle

AUTH_TYPE_LABELS: Final = {
    AuthType.NONE: "Sin auth",
    AuthType.BEARER: "Bearer",
    AuthType.BASIC: "Basic",
    AuthType.API_KEY: "API key",
}
_LOCATION_LABELS: Final = {
    ApiKeyLocation.HEADER: "En un header",
    ApiKeyLocation.QUERY: "En la URL",
}


@ft.component
def AuthEditor(
    auth: Auth,
    on_edit: Callable[[Callable[[Auth], Auth]], None],
) -> ft.Control:
    """Tipo de autenticación y los campos que pida."""
    fields: list[ft.Control]
    match auth.type:
        case AuthType.NONE:
            fields = [
                ft.Text(
                    "Esta petición no lleva autenticación.",
                    style=AuthEditorStyle.EMPTY_TEXT,
                )
            ]
        case AuthType.BEARER:
            fields = [
                FormInput(
                    label="Token",
                    value=auth.token,
                    on_change=lambda token: on_edit(
                        lambda current: replace(current, token=token)
                    ),
                    hint="{{token}}",
                    secret=True,
                )
            ]
        case AuthType.BASIC:
            fields = [
                FormInput(
                    label="Usuario",
                    value=auth.username,
                    on_change=lambda username: on_edit(
                        lambda current: replace(current, username=username)
                    ),
                ),
                FormInput(
                    label="Contraseña",
                    value=auth.password,
                    on_change=lambda password: on_edit(
                        lambda current: replace(current, password=password)
                    ),
                    secret=True,
                ),
            ]
        case AuthType.API_KEY:
            fields = [
                FormInput(
                    label="Nombre",
                    value=auth.key_name,
                    on_change=lambda name: on_edit(
                        lambda current: replace(current, key_name=name)
                    ),
                    hint="X-API-Key",
                ),
                FormInput(
                    label="Valor",
                    value=auth.key_value,
                    on_change=lambda secret: on_edit(
                        lambda current: replace(current, key_value=secret)
                    ),
                    secret=True,
                ),
                ChoiceSelector(
                    labels=_LOCATION_LABELS,
                    selected=auth.key_location,
                    on_change=lambda location: on_edit(
                        lambda current: replace(current, key_location=location)
                    ),
                ),
            ]

    return ft.Column(
        controls=[
            ChoiceSelector(
                labels=AUTH_TYPE_LABELS,
                selected=auth.type,
                on_change=lambda auth_type: on_edit(
                    lambda current: replace(current, type=auth_type)
                ),
            ),
            *fields,
        ],
        spacing=AuthEditorStyle.SPACING,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
