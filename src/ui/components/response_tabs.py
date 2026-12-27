import flet as ft

from core.models import ResponseData
from ui.components.response_body import ResponseBody
from ui.components.response_headers import ResponseHeaders
from ui.styles import ResponseTabsStyle


@ft.component
def ResponseTabs(response: ResponseData) -> ft.Control:
    """Pestañas para alternar entre el cuerpo y los headers."""
    return ft.Tabs(
        length=2,
        expand=True,
        content=ft.Column(
            controls=[
                ft.TabBar(
                    tabs=[
                        ft.Tab(label="Body"),
                        ft.Tab(label=f"Headers ({len(response.headers)})"),
                    ],
                ),
                ft.TabBarView(
                    controls=[
                        ft.Container(
                            content=ResponseBody(response),
                            padding=ResponseTabsStyle.CONTENT_PADDING,
                        ),
                        ft.Container(
                            content=ResponseHeaders(response.headers),
                            padding=ResponseTabsStyle.CONTENT_PADDING,
                        ),
                    ],
                    expand=True,
                ),
            ],
            expand=True,
        ),
    )
