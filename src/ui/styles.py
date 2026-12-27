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


class RequestPanelStyle:
    EXPAND: Final = 1  # reparto del alto frente a ResponsePanelStyle.EXPAND
    PADDING: Final = Spacing.MD
    CONTENT_PADDING: Final = ft.Padding.only(top=Spacing.SM)
    SPACING: Final = 0
    BGCOLOR: Final = Palette.SURFACE
    BORDER_COLOR: Final = Palette.BORDER
    BORDER_WIDTH: Final = 1
    BORDER_RADIUS: Final = Radius.MD


class KeyValueEditorStyle:
    SPACING: Final = Spacing.XS


class KeyValueRowStyle:
    SPACING: Final = Spacing.SM
    KEY_EXPAND: Final = 2
    VALUE_EXPAND: Final = 3
    BORDER: Final = _INPUT_BORDER
    TEXT: Final = _MONO_TEXT
    DELETE_ICON: Final = ft.Icons.DELETE_OUTLINE


class ChoiceSelectorStyle:
    BUTTON: Final = ft.ButtonStyle(
        shape=ft.RoundedRectangleBorder(radius=Radius.SM),
        visual_density=ft.VisualDensity.COMPACT,
    )


class FormInputStyle:
    BORDER: Final = _INPUT_BORDER
    TEXT: Final = _MONO_TEXT


class AuthEditorStyle:
    SPACING: Final = Spacing.SM
    EMPTY_TEXT: Final = ft.TextStyle(size=FontSize.BODY, color=Palette.MUTED)


class BodyEditorStyle:
    SPACING: Final = Spacing.SM
    EMPTY_TEXT: Final = ft.TextStyle(size=FontSize.BODY, color=Palette.MUTED)


class TextEditorStyle:
    BORDER: Final = _INPUT_BORDER
    TEXT: Final = _MONO_TEXT


class JsonEditorStyle:
    SPACING: Final = Spacing.XS


class JsonStatusBarStyle:
    SPACING: Final = Spacing.SM
    ICON_SIZE: Final = 16
    TEXT: Final = ft.TextStyle(size=FontSize.SMALL)
    EMPTY_ICON: Final = ft.Icons.DATA_OBJECT
    EMPTY_COLOR: Final = Palette.MUTED
    VALID_ICON: Final = ft.Icons.CHECK_CIRCLE_OUTLINE
    VALID_COLOR: Final = Palette.GREEN
    ERROR_ICON: Final = ft.Icons.ERROR_OUTLINE
    ERROR_COLOR: Final = Palette.RED
    FORMAT_ICON: Final = ft.Icons.AUTO_FIX_HIGH


class OptionsEditorStyle:
    SPACING: Final = Spacing.MD


class TimeoutInputStyle:
    WIDTH: Final = 280
    SPACING: Final = Spacing.XS
    BORDER: Final = _INPUT_BORDER
    TEXT: Final = _MONO_TEXT
    ERROR_TEXT: Final = ft.TextStyle(size=FontSize.SMALL, color=Palette.RED)


class ResponsePanelStyle:
    EXPAND: Final = 1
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
