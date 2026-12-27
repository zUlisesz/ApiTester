"""Componente raíz: reparte el estado entre los elementos."""

import flet as ft

from state.app_state import AppState
from ui.components.request_bar import RequestBar
from ui.components.request_panel import RequestPanel
from ui.components.response_panel import ResponsePanel
from ui.styles import AppLayoutStyle


@ft.component
def App(state: AppState) -> ft.Control:
    # Al recibir un observable, el componente se repinta cuando este cambia
    return ft.Container(
        content=ft.Column(
            controls=[
                RequestBar(
                    method=state.spec.method,
                    url=state.spec.url,
                    is_sending=state.is_sending,
                    on_method_change=state.set_method,
                    on_url_change=state.set_url,
                    on_send=state.send,
                ),
                RequestPanel(
                    spec=state.spec,
                    on_params_edit=state.edit_params,
                    on_headers_edit=state.edit_headers,
                    on_auth_edit=state.edit_auth,
                    on_body_edit=state.edit_body,
                    on_timeout_change=state.set_timeout,
                    on_verify_ssl_change=state.set_verify_ssl,
                ),
                ResponsePanel(
                    response=state.response,
                    error=state.error,
                    warning=state.warning,
                    is_sending=state.is_sending,
                ),
            ],
            spacing=AppLayoutStyle.SPACING,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            expand=True,
        ),
        padding=AppLayoutStyle.PADDING,
        expand=True,
    )
