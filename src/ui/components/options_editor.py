from collections.abc import Callable

import flet as ft

from ui.components.feedback import Notice
from ui.components.timeout_input import TimeoutInput
from ui.styles import OptionsEditorStyle


@ft.component
def OptionsEditor(
    timeout_seconds: float,
    verify_ssl: bool,
    on_timeout_change: Callable[[float], None],
    on_verify_ssl_change: Callable[[bool], None],
) -> ft.Control:
    """Ajustes del envío: timeout y verificación SSL."""

    def toggle_ssl(event: ft.Event[ft.Switch]) -> None:
        on_verify_ssl_change(event.control.value)

    controls: list[ft.Control] = [
        TimeoutInput(
            seconds=timeout_seconds,
            on_change=on_timeout_change,
        ),
        ft.Switch(
            label="Verificar certificado SSL",
            value=verify_ssl,
            on_change=toggle_ssl,
        ),
    ]
    if not verify_ssl:
        controls.append(
            Notice("Sin verificar el certificado, úsalo solo en entornos tuyos.")
        )

    return ft.Column(
        controls=controls,
        spacing=OptionsEditorStyle.SPACING,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
