import asyncio
from typing import Final

import flet as ft

from core.formatting import format_body
from core.models import ResponseData
from ui.styles import CopyButtonStyle

_CONFIRMATION_SECONDS: Final = 1.5


@ft.component
def CopyButton(response: ResponseData) -> ft.Control:
    """Copia el cuerpo completo, tal como se muestra."""
    copied, set_copied = ft.use_state(False)

    async def copy() -> None:
        await ft.Clipboard().set(format_body(response))
        set_copied(True)
        await asyncio.sleep(_CONFIRMATION_SECONDS)
        set_copied(False)

    return ft.TextButton(
        content="Copiado" if copied else "Copiar",
        icon=CopyButtonStyle.DONE_ICON if copied else CopyButtonStyle.ICON,
        on_click=copy,
        disabled=response.is_binary,
        tooltip="Copiar el cuerpo de la respuesta",
        style=CopyButtonStyle.BUTTON,
    )
