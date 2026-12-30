import flet as ft

from ui.styles import RequestTabLabelStyle


@ft.component
def RequestTabLabel(
    title: str,
    detail: str,
) -> ft.Control:
    """Nombre de la pestaña y, debajo, cuántas filas o qué tipo lleva."""
    lines: list[ft.Control] = [ft.Text(title)]
    if detail:
        lines.append(ft.Text(detail, style=RequestTabLabelStyle.DETAIL_TEXT))
    return ft.Column(
        controls=lines,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=RequestTabLabelStyle.SPACING,
        tight=True,
    )
