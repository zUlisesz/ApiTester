import flet as ft

from ui.styles import ResponseHeadersStyle


@ft.component
def ResponseHeaders(headers: tuple[tuple[str, str], ...]) -> ft.Control:
    """Un header por fila: nombre y valor."""
    return ft.Column(
        controls=[
            ft.Row(
                controls=[
                    ft.Text(
                        name,
                        style=ResponseHeadersStyle.NAME_TEXT,
                        width=ResponseHeadersStyle.NAME_WIDTH,
                        selectable=True,
                    ),
                    ft.Text(
                        value,
                        style=ResponseHeadersStyle.VALUE_TEXT,
                        selectable=True,
                        expand=True,
                    ),
                ],
                spacing=ResponseHeadersStyle.COLUMN_SPACING,
                vertical_alignment=ft.CrossAxisAlignment.START,
            )
            for name, value in headers
        ],
        spacing=ResponseHeadersStyle.SPACING,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
