from collections.abc import Callable

import flet as ft

from state.dialog_state import Confirmation
from ui.styles import ConfirmDialogStyle


def confirm_dialog(
    confirmation: Confirmation,
    on_confirm: Callable[[], None],
    on_cancel: Callable[[], None],
) -> ft.AlertDialog:
    """Pregunta antes de borrar o descartar."""
    return ft.AlertDialog(
        modal=True,
        title=ft.Text(confirmation.title),
        content=ft.Text(confirmation.message),
        actions=[
            ft.TextButton(
                content="Cancelar",
                on_click=on_cancel,
                style=ConfirmDialogStyle.BUTTON,
            ),
            ft.FilledButton(
                content=confirmation.action,
                on_click=on_confirm,
                style=ConfirmDialogStyle.BUTTON,
            ),
        ],
        on_dismiss=on_cancel,
    )
