from collections.abc import Callable

import flet as ft

from core.models import Auth, AuthType, Body, BodyType, RequestSpec
from core.rows import RowsEdit, count_active
from ui.components.auth_editor import AUTH_TYPE_LABELS, AuthEditor
from ui.components.body_editor import BODY_TYPE_LABELS, BodyEditor
from ui.components.key_value_editor import KeyValueEditor
from ui.components.options_editor import OptionsEditor
from ui.styles import RequestPanelStyle


@ft.component
def RequestPanel(
    spec: RequestSpec,
    on_params_edit: Callable[[RowsEdit], None],
    on_headers_edit: Callable[[RowsEdit], None],
    on_auth_edit: Callable[[Callable[[Auth], Auth]], None],
    on_body_edit: Callable[[Callable[[Body], Body]], None],
    on_timeout_change: Callable[[float], None],
    on_verify_ssl_change: Callable[[bool], None],
) -> ft.Control:
    """Recuadro con una pestaña por cada parte editable de la petición."""
    # La pestaña elegida se guarda aquí para que no se pierda al repintar
    selected_tab, set_selected_tab = ft.use_state(0)

    def select_tab(event: ft.Event[ft.Tabs]) -> None:
        set_selected_tab(event.control.selected_index)

    tabs: list[tuple[str, ft.Control]] = [
        (
            _with_count("Params", count_active(spec.params)),
            KeyValueEditor(
                rows=spec.params,
                key_hint="parámetro",
                value_hint="valor",
                on_edit=on_params_edit,
            ),
        ),
        (
            _with_count("Headers", count_active(spec.headers)),
            KeyValueEditor(
                rows=spec.headers,
                key_hint="header",
                value_hint="valor",
                on_edit=on_headers_edit,
            ),
        ),
        (
            "Auth"
            if spec.auth.type is AuthType.NONE
            else f"Auth · {AUTH_TYPE_LABELS[spec.auth.type]}",
            AuthEditor(
                auth=spec.auth,
                on_edit=on_auth_edit,
            ),
        ),
        (
            "Body"
            if spec.body.type is BodyType.NONE
            else f"Body · {BODY_TYPE_LABELS[spec.body.type]}",
            BodyEditor(
                body=spec.body,
                on_edit=on_body_edit,
            ),
        ),
        (
            "Opciones",
            OptionsEditor(
                timeout_seconds=spec.timeout_seconds,
                verify_ssl=spec.verify_ssl,
                on_timeout_change=on_timeout_change,
                on_verify_ssl_change=on_verify_ssl_change,
            ),
        ),
    ]

    return ft.Container(
        content=ft.Tabs(
            length=len(tabs),
            selected_index=selected_tab,
            on_change=select_tab,
            expand=True,
            content=ft.Column(
                controls=[
                    ft.TabBar(
                        tabs=[ft.Tab(label=label) for label, _ in tabs],
                    ),
                    ft.TabBarView(
                        controls=[
                            ft.Container(
                                content=editor,
                                padding=RequestPanelStyle.CONTENT_PADDING,
                            )
                            for _, editor in tabs
                        ],
                        expand=True,
                    ),
                ],
                spacing=RequestPanelStyle.SPACING,
                expand=True,
            ),
        ),
        padding=RequestPanelStyle.PADDING,
        bgcolor=RequestPanelStyle.BGCOLOR,
        border=ft.Border.all(
            width=RequestPanelStyle.BORDER_WIDTH,
            color=RequestPanelStyle.BORDER_COLOR,
        ),
        border_radius=RequestPanelStyle.BORDER_RADIUS,
        expand=RequestPanelStyle.EXPAND,
    )


def _with_count(
    title: str,
    count: int,
) -> str:
    return f"{title} ({count})" if count else title
