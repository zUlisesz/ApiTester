"""Aspecto de cada elemento de la interfaz.

Cada componente de `ui/components` lee su apariencia de la clase que lleva su
nombre: `SendButton` usa `SendButtonStyle`. Para cambiar el diseño basta con
editar este archivo y `theme.py`, sin tocar los componentes.
"""

from typing import Final

import flet as ft

from core.models import HttpMethod
from ui.theme import Font, FontSize, Palette, Radius, Spacing

_MONO_TEXT: Final = ft.TextStyle(
    size=FontSize.BODY,
    font_family=Font.MONO,
    font_family_fallback=list(Font.MONO_FALLBACK),
)
_INPUT_BORDER: Final = ft.OutlineInputBorder(border_radius=Radius.SM)


class AppLayoutStyle:
    PADDING: Final = Spacing.LG
    SPACING: Final = Spacing.MD


class RequestBarStyle:
    SPACING: Final = Spacing.SM


class MethodSelectorStyle:
    WIDTH: Final = 140
    BORDER: Final = _INPUT_BORDER
    COLORS: Final = {
        HttpMethod.GET: Palette.GREEN,
        HttpMethod.POST: Palette.ORANGE,
        HttpMethod.PUT: Palette.BLUE,
        HttpMethod.PATCH: Palette.PURPLE,
        HttpMethod.DELETE: Palette.RED,
    }

    @classmethod
    def text(
        cls,
        method: HttpMethod,
    ) -> ft.TextStyle:
        return ft.TextStyle(
            size=FontSize.MEDIUM,
            weight=ft.FontWeight.BOLD,
            color=cls.COLORS[method],
        )


class UrlInputStyle:
    BORDER: Final = _INPUT_BORDER
    TEXT: Final = _MONO_TEXT


class SendButtonStyle:
    HEIGHT: Final = 48
    ICON: Final = ft.Icons.SEND
    BUTTON: Final = ft.ButtonStyle(
        shape=ft.RoundedRectangleBorder(radius=Radius.SM),
    )


class ResponsePanelStyle:
    PADDING: Final = Spacing.MD
    BGCOLOR: Final = Palette.SURFACE
    BORDER_COLOR: Final = Palette.BORDER
    BORDER_WIDTH: Final = 1
    BORDER_RADIUS: Final = Radius.MD


class ResponseViewStyle:
    SPACING: Final = Spacing.SM


class ResponseStatusBarStyle:
    SPACING: Final = Spacing.LG
    BADGE_PADDING: Final = ft.Padding.symmetric(
        horizontal=Spacing.SM,
        vertical=Spacing.XS,
    )
    BADGE_RADIUS: Final = Radius.SM
    BADGE_TEXT: Final = ft.TextStyle(
        size=FontSize.BODY,
        weight=ft.FontWeight.BOLD,
        color=Palette.ON_STATUS,
    )
    METRIC_TEXT: Final = ft.TextStyle(size=FontSize.BODY, color=Palette.MUTED)

    @staticmethod
    def badge_color(status_code: int) -> ft.Colors:
        if status_code < 300:
            return Palette.GREEN
        if status_code < 400:
            return Palette.BLUE
        if status_code < 500:
            return Palette.ORANGE
        return Palette.RED


class ResponseTabsStyle:
    CONTENT_PADDING: Final = ft.Padding.only(top=Spacing.MD)


class ResponseBodyStyle:
    SPACING: Final = Spacing.SM
    TEXT: Final = _MONO_TEXT


class ResponseHeadersStyle:
    SPACING: Final = Spacing.XS
    COLUMN_SPACING: Final = Spacing.MD
    NAME_WIDTH: Final = 220
    NAME_TEXT: Final = ft.TextStyle(size=FontSize.BODY, weight=ft.FontWeight.BOLD)
    VALUE_TEXT: Final = _MONO_TEXT


class EmptyStateStyle:
    SPACING: Final = Spacing.SM
    ICON: Final = ft.Icons.SWAP_HORIZ
    ICON_SIZE: Final = 40
    COLOR: Final = Palette.MUTED
    TEXT: Final = ft.TextStyle(size=FontSize.MEDIUM, color=Palette.MUTED)


class LoadingIndicatorStyle:
    SIZE: Final = 32
    STROKE_WIDTH: Final = 3


class ErrorMessageStyle:
    SPACING: Final = Spacing.SM
    ICON: Final = ft.Icons.ERROR_OUTLINE
    ICON_SIZE: Final = 40
    COLOR: Final = Palette.RED
    TEXT: Final = ft.TextStyle(size=FontSize.MEDIUM)


class NoticeStyle:
    SPACING: Final = Spacing.SM
    ICON: Final = ft.Icons.INFO_OUTLINE
    ICON_SIZE: Final = 16
    COLOR: Final = Palette.ORANGE
    TEXT: Final = ft.TextStyle(size=FontSize.SMALL, color=Palette.ORANGE)
