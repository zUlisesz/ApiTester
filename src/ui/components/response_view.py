import flet as ft

from core.models import ResponseData
from ui.components.feedback import Notice
from ui.components.response_status_bar import ResponseStatusBar
from ui.components.response_tabs import ResponseTabs
from ui.styles import ResponseViewStyle


@ft.component
def ResponseView(
    response: ResponseData,
    warning: str,
) -> ft.Control:
    """Una respuesta completa: estado, avisos y contenido."""
    notices = [
        f"Redirigida ({status_code}) desde {url}"
        for status_code, url in response.redirects
    ]
    if warning:
        notices.append(warning)

    return ft.Column(
        controls=[
            ResponseStatusBar(response),
            *[Notice(message) for message in notices],
            ResponseTabs(response),
        ],
        spacing=ResponseViewStyle.SPACING,
        expand=True,
    )
