from collections.abc import Callable

import flet as ft

from state.app_state import AppState
from ui.components.request_bar import RequestBar
from ui.components.request_panel import RequestPanel
from ui.components.response_panel import ResponsePanel
from ui.styles import WorkbenchStyle


@ft.component
def Workbench(
    app: AppState,
    on_save: Callable[[], None],
) -> ft.Control:
    """La petición que se está editando y su respuesta."""
    # Al recibir un observable, el componente se repinta cuando este cambia
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(
                    content=RequestBar(
                        method=app.spec.method,
                        url=app.spec.url,
                        is_sending=app.is_sending,
                        on_method_change=app.set_method,
                        on_url_change=app.set_url,
                        on_send=app.send,
                        on_save=on_save,
                    ),
                    padding=WorkbenchStyle.BAR_PADDING,
                    border=WorkbenchStyle.BAR_BORDER,
                ),
                ft.Row(
                    controls=[
                        RequestPanel(
                            spec=app.spec,
                            on_params_edit=app.edit_params,
                            on_headers_edit=app.edit_headers,
                            on_auth_edit=app.edit_auth,
                            on_body_edit=app.edit_body,
                            on_timeout_change=app.set_timeout,
                            on_verify_ssl_change=app.set_verify_ssl,
                        ),
                        ResponsePanel(
                            response=app.response,
                            error=app.error,
                            warning=app.warning,
                            is_sending=app.is_sending,
                        ),
                    ],
                    spacing=WorkbenchStyle.SPACING,
                    vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                    expand=True,
                ),
            ],
            spacing=WorkbenchStyle.SPACING,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            expand=True,
        ),
        expand=True,
    )
