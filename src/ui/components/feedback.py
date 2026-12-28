"""Mensajes: vacío, cargando, error, avisos y pistas."""

import flet as ft

from ui.styles import (
    EmptyStateStyle,
    ErrorMessageStyle,
    HintStyle,
    LoadingIndicatorStyle,
    NoticeStyle,
)


@ft.component
def EmptyState() -> ft.Control:
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Icon(
                    EmptyStateStyle.ICON,
                    size=EmptyStateStyle.ICON_SIZE,
                    color=EmptyStateStyle.COLOR,
                ),
                ft.Text(
                    "Envía una petición para ver la respuesta",
                    style=EmptyStateStyle.TEXT,
                ),
            ],
            spacing=EmptyStateStyle.SPACING,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            tight=True,
        ),
        alignment=ft.Alignment.CENTER,
        expand=True,
    )


@ft.component
def LoadingIndicator() -> ft.Control:
    return ft.Container(
        content=ft.ProgressRing(
            width=LoadingIndicatorStyle.SIZE,
            height=LoadingIndicatorStyle.SIZE,
            stroke_width=LoadingIndicatorStyle.STROKE_WIDTH,
        ),
        alignment=ft.Alignment.CENTER,
        expand=True,
    )


@ft.component
def ErrorMessage(message: str) -> ft.Control:
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Icon(
                    ErrorMessageStyle.ICON,
                    size=ErrorMessageStyle.ICON_SIZE,
                    color=ErrorMessageStyle.COLOR,
                ),
                ft.Text(
                    message,
                    style=ErrorMessageStyle.TEXT,
                    text_align=ft.TextAlign.CENTER,
                    selectable=True,
                ),
            ],
            spacing=ErrorMessageStyle.SPACING,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            tight=True,
        ),
        alignment=ft.Alignment.CENTER,
        expand=True,
    )


@ft.component
def Notice(message: str) -> ft.Control:
    """Aviso de una línea que acompaña a la respuesta."""
    return ft.Row(
        controls=[
            ft.Icon(
                NoticeStyle.ICON,
                size=NoticeStyle.ICON_SIZE,
                color=NoticeStyle.COLOR,
            ),
            ft.Text(
                message,
                style=NoticeStyle.TEXT,
                expand=True,
            ),
        ],
        spacing=NoticeStyle.SPACING,
    )


@ft.component
def Hint(message: str) -> ft.Control:
    """Texto discreto para listas vacías y ayudas."""
    return ft.Container(
        content=ft.Text(
            message,
            style=HintStyle.TEXT,
        ),
        padding=HintStyle.PADDING,
    )
