from collections.abc import Callable
from typing import Final

import flet as ft

from core.models import EnvironmentSet
from ui.components.feedback import Notice
from ui.styles import EnvironmentPickerStyle

# Los nombres se guardan sin espacios alrededor: este valor no choca con ninguno
_NO_ENVIRONMENT: Final = " "


@ft.component
def EnvironmentPicker(
    environments: EnvironmentSet,
    error: str,
    on_select: Callable[[str], None],
    on_edit: Callable[[], None],
) -> ft.Control:
    """Qué entorno se usa al enviar, y el acceso a editarlos."""

    def select(event: ft.Event[ft.Dropdown]) -> None:
        on_select((event.control.value or "").strip())

    row = ft.Row(
        controls=[
            ft.Dropdown(
                label="Entorno",
                value=environments.active or _NO_ENVIRONMENT,
                options=[
                    ft.DropdownOption(key=_NO_ENVIRONMENT, text="Sin entorno"),
                    *[
                        ft.DropdownOption(key=item.name, text=item.name)
                        for item in environments.environments
                    ],
                ],
                on_select=select,
                expand=True,
                dense=True,
                border=EnvironmentPickerStyle.BORDER,
                text_style=EnvironmentPickerStyle.TEXT,
            ),
            ft.IconButton(
                icon=EnvironmentPickerStyle.EDIT_ICON,
                on_click=on_edit,
                tooltip="Editar entornos",
            ),
        ],
        spacing=EnvironmentPickerStyle.SPACING,
    )

    controls: list[ft.Control] = [row]
    if error:
        controls.append(Notice(error))

    return ft.Column(
        controls=controls,
        spacing=EnvironmentPickerStyle.SPACING,
        tight=True,
    )
