import flet as ft

from core.models import ResponseData
from ui.components.feedback import EmptyState, ErrorMessage, LoadingIndicator
from ui.components.response_view import ResponseView
from ui.styles import ResponsePanelStyle


@ft.component
def ResponsePanel(
    response: ResponseData | None,
    error: str,
    warning: str,
    is_sending: bool,
) -> ft.Control:
    """Recuadro que muestra lo que corresponda según el envío."""
    content: ft.Control
    if is_sending:
        content = LoadingIndicator()
    elif error:
        content = ErrorMessage(error)
    elif response is None:
        content = EmptyState()
    else:
        content = ResponseView(response, warning)

    return ft.Container(
        content=content,
        padding=ResponsePanelStyle.PADDING,
        bgcolor=ResponsePanelStyle.BGCOLOR,
        border=ft.Border.all(
            width=ResponsePanelStyle.BORDER_WIDTH,
            color=ResponsePanelStyle.BORDER_COLOR,
        ),
        border_radius=ResponsePanelStyle.BORDER_RADIUS,
        expand=ResponsePanelStyle.EXPAND,
    )
