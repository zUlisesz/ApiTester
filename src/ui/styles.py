"""Aspecto de cada elemento de la interfaz.

Cada componente de `ui/components` lee su apariencia de la clase que lleva su
nombre: `SendButton` usa `SendButtonStyle`. Para cambiar el diseño basta con
editar este archivo y `theme.py`, sin tocar los componentes.
"""

from typing import Final

import flet as ft

from core.json_tokens import TokenKind
from core.models import HttpMethod
from ui.theme import Font, FontSize, Palette, Radius, Spacing

_MONO_TEXT: Final = ft.TextStyle(
    size=FontSize.BODY,
    font_family=Font.MONO,
    font_family_fallback=list(Font.MONO_FALLBACK),
)
_INPUT_BORDER: Final = ft.OutlineInputBorder(border_radius=Radius.SM)
_BUTTON_SHAPE: Final = ft.RoundedRectangleBorder(radius=Radius.SM)
_MUTED_TEXT: Final = ft.TextStyle(size=FontSize.SMALL, color=Palette.MUTED)
_ERROR_TEXT: Final = ft.TextStyle(size=FontSize.SMALL, color=Palette.ERROR)
_METHOD_COLORS: Final = {
    HttpMethod.GET: Palette.GET,
    HttpMethod.POST: Palette.POST,
    HttpMethod.PUT: Palette.PATCH,
    HttpMethod.PATCH: Palette.PATCH,
    HttpMethod.DELETE: Palette.DELETE,
}
_METHOD_TINTS: Final = {
    HttpMethod.GET: Palette.GET_TINT,
    HttpMethod.POST: Palette.POST_TINT,
    HttpMethod.PUT: Palette.PATCH_TINT,
    HttpMethod.PATCH: Palette.PATCH_TINT,
    HttpMethod.DELETE: Palette.DELETE_TINT,
}


def _mono_text(color: ft.Colors) -> ft.TextStyle:
    return ft.TextStyle(
        size=FontSize.BODY,
        font_family=Font.MONO,
        font_family_fallback=list(Font.MONO_FALLBACK),
        color=color,
    )


def _status_color(status_code: int) -> ft.Colors:
    if status_code < 300:
        return Palette.SUCCESS
    if status_code < 400:
        return Palette.TEXT_SOFT
    return Palette.ERROR


class AppStyle:
    SPACING: Final = 0


class WorkbenchStyle:
    SPACING: Final = 0
    BAR_PADDING: Final = Spacing.LG
    BAR_BORDER: Final = ft.Border.only(
        bottom=ft.BorderSide(width=1, color=Palette.BORDER)
    )


class SidebarStyle:
    WIDTH: Final = 300
    PADDING: Final = Spacing.SM
    SPACING: Final = Spacing.SM
    CONTENT_PADDING: Final = ft.Padding.only(top=Spacing.SM)
    BGCOLOR: Final = Palette.SURFACE
    BORDER: Final = ft.Border.only(right=ft.BorderSide(width=1, color=Palette.BORDER))


class EnvironmentPickerStyle:
    SPACING: Final = Spacing.XS
    BORDER: Final = _INPUT_BORDER
    TEXT: Final = ft.TextStyle(size=FontSize.BODY)
    EDIT_ICON: Final = ft.Icons.TUNE


class NewRequestButtonStyle:
    ICON: Final = ft.Icons.ADD
    BUTTON: Final = ft.ButtonStyle(shape=_BUTTON_SHAPE)


class SavedListStyle:
    SPACING: Final = Spacing.XS


class SavedItemStyle:
    SPACING: Final = Spacing.SM
    PADDING: Final = ft.Padding.only(left=Spacing.SM)
    RADIUS: Final = Radius.SM
    SELECTED_BGCOLOR: Final = Palette.SELECTED
    NAME_TEXT: Final = ft.TextStyle(size=FontSize.BODY)
    DELETE_ICON: Final = ft.Icons.DELETE_OUTLINE
    DELETE_ICON_SIZE: Final = 16


class HistoryListStyle:
    SPACING: Final = Spacing.XS
    CLEAR_ICON: Final = ft.Icons.DELETE_SWEEP_OUTLINED
    HOST_TEXT: Final = ft.TextStyle(
        size=FontSize.SMALL,
        font_family=Font.MONO,
        color=Palette.MUTED,
    )


class MethodBadgeStyle:
    WIDTH: Final = 72  # también es el de la hora: cabe «27/12 21:55»
    PADDING: Final = ft.Padding.symmetric(horizontal=6, vertical=2)
    RADIUS: Final = Radius.XS

    @staticmethod
    def text(method: HttpMethod) -> ft.TextStyle:
        return ft.TextStyle(
            size=FontSize.TINY,
            weight=ft.FontWeight.BOLD,
            color=_METHOD_COLORS[method],
        )

    @staticmethod
    def tint(method: HttpMethod) -> ft.Colors:
        return _METHOD_TINTS[method]


class HistoryItemStyle:
    SPACING: Final = Spacing.XS
    ROW_SPACING: Final = Spacing.SM
    PADDING: Final = Spacing.SM
    RADIUS: Final = Radius.SM
    URL_TEXT: Final = ft.TextStyle(size=FontSize.BODY, font_family=Font.MONO)
    DETAILS_TEXT: Final = ft.TextStyle(size=FontSize.SMALL, color=Palette.META)
    ERROR_COLOR: Final = Palette.ERROR
    TIME_WIDTH: Final = MethodBadgeStyle.WIDTH
    ELAPSED_WIDTH: Final = 56
    BAR_HEIGHT: Final = 3
    BAR_RADIUS: Final = 2
    BAR_BGCOLOR: Final = Palette.TRACK

    @staticmethod
    def outcome_text(color: ft.Colors) -> ft.TextStyle:
        return ft.TextStyle(
            size=FontSize.BODY,
            weight=ft.FontWeight.BOLD,
            color=color,
        )

    @staticmethod
    def status_color(status_code: int) -> ft.Colors:
        # En la lista, el éxito va casi neutro para que resalten los errores
        if status_code < 300:
            return Palette.SUCCESS_SOFT
        return _status_color(status_code)

    @staticmethod
    def latency_color(elapsed_ms: float) -> ft.Colors:
        if elapsed_ms < 300:
            return Palette.FAST
        if elapsed_ms < 1000:
            return Palette.MEDIUM
        return Palette.SLOW


class ThemeToggleStyle:
    ICONS: Final = {
        ft.ThemeMode.SYSTEM: ft.Icons.BRIGHTNESS_AUTO,
        ft.ThemeMode.LIGHT: ft.Icons.LIGHT_MODE,
        ft.ThemeMode.DARK: ft.Icons.DARK_MODE,
    }
    BUTTON: Final = ft.ButtonStyle(shape=_BUTTON_SHAPE)


class SaveButtonStyle:
    ICON: Final = ft.Icons.SAVE_OUTLINED


class CopyButtonStyle:
    ICON: Final = ft.Icons.CONTENT_COPY
    DONE_ICON: Final = ft.Icons.CHECK
    BUTTON: Final = ft.ButtonStyle(shape=_BUTTON_SHAPE)


class ConfirmDialogStyle:
    BUTTON: Final = ft.ButtonStyle(shape=_BUTTON_SHAPE)


class SaveDialogStyle:
    WIDTH: Final = 360
    SPACING: Final = Spacing.SM
    BUTTON: Final = ft.ButtonStyle(shape=_BUTTON_SHAPE)
    ERROR_TEXT: Final = _ERROR_TEXT


class EnvironmentsDialogStyle:
    BUTTON: Final = ft.ButtonStyle(shape=_BUTTON_SHAPE)


class EnvironmentsEditorStyle:
    WIDTH: Final = 640
    HEIGHT: Final = 380
    LIST_WIDTH: Final = 180
    SPACING: Final = Spacing.SM
    DIVIDER_WIDTH: Final = Spacing.LG
    ADD_ICON: Final = ft.Icons.ADD
    DELETE_ICON: Final = ft.Icons.DELETE_OUTLINE
    ERROR_TEXT: Final = _ERROR_TEXT


class EnvironmentItemStyle:
    PADDING: Final = Spacing.SM
    RADIUS: Final = Radius.SM
    SELECTED_BGCOLOR: Final = Palette.SELECTED
    TEXT: Final = ft.TextStyle(size=FontSize.BODY)


class HintStyle:
    PADDING: Final = Spacing.SM
    TEXT: Final = _MUTED_TEXT


class RequestBarStyle:
    SPACING: Final = Spacing.SM


class MethodSelectorStyle:
    WIDTH: Final = 140
    # Al ir relleno, sin color propio su borde saldría más marcado que el resto
    BORDER: Final = ft.OutlineInputBorder(
        border_radius=Radius.SM,
        side=ft.BorderSide(color=Palette.CONTROL_BORDER),
    )

    @staticmethod
    def text(method: HttpMethod) -> ft.TextStyle:
        return ft.TextStyle(
            size=FontSize.MEDIUM,
            weight=ft.FontWeight.BOLD,
            color=_METHOD_COLORS[method],
        )

    @staticmethod
    def tint(method: HttpMethod) -> ft.Colors:
        return _METHOD_TINTS[method]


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
    # Estrecho para que quepan las cinco pestañas con la ventana al mínimo
    TAB_PADDING: Final = ft.Padding.symmetric(horizontal=Spacing.XS)
    EXPAND: Final = 3  # reparto del ancho frente a ResponsePanelStyle.EXPAND
    PADDING: Final = Spacing.MD
    CONTENT_PADDING: Final = ft.Padding.only(top=Spacing.SM)
    SPACING: Final = 0
    BGCOLOR: Final = Palette.BACKGROUND
    BORDER: Final = ft.Border.only(right=ft.BorderSide(width=1, color=Palette.BORDER))


class RequestTabLabelStyle:
    SPACING: Final = 0
    DETAIL_TEXT: Final = ft.TextStyle(size=FontSize.TINY)


class KeyValueEditorStyle:
    SPACING: Final = Spacing.XS


class KeyValueRowStyle:
    SPACING: Final = Spacing.SM
    KEY_EXPAND: Final = 2
    VALUE_EXPAND: Final = 3
    BORDER: Final = _INPUT_BORDER
    DELETE_ICON: Final = ft.Icons.DELETE_OUTLINE

    @staticmethod
    def key_text(enabled: bool) -> ft.TextStyle:
        return _mono_text(Palette.JSON_KEY if enabled else Palette.META)

    @staticmethod
    def value_text(enabled: bool) -> ft.TextStyle:
        return _mono_text(Palette.JSON_VALUE if enabled else Palette.META)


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
    VALID_COLOR: Final = Palette.SUCCESS
    ERROR_ICON: Final = ft.Icons.ERROR_OUTLINE
    ERROR_COLOR: Final = Palette.ERROR
    FORMAT_ICON: Final = ft.Icons.AUTO_FIX_HIGH


class OptionsEditorStyle:
    SPACING: Final = Spacing.MD


class TimeoutInputStyle:
    WIDTH: Final = 280
    SPACING: Final = Spacing.XS
    BORDER: Final = _INPUT_BORDER
    TEXT: Final = _MONO_TEXT
    ERROR_TEXT: Final = ft.TextStyle(size=FontSize.SMALL, color=Palette.ERROR)


class ResponsePanelStyle:
    EXPAND: Final = 4
    PADDING: Final = Spacing.LG
    BGCOLOR: Final = Palette.SURFACE_RESPONSE


class ResponseViewStyle:
    SPACING: Final = Spacing.SM


class ResponseStatusBarStyle:
    SPACING: Final = Spacing.LG
    REASON_TEXT: Final = ft.TextStyle(size=FontSize.MEDIUM, weight=ft.FontWeight.W_600)
    METRIC_TEXT: Final = ft.TextStyle(size=FontSize.BODY, color=Palette.TEXT_SOFT)

    @staticmethod
    def code_text(status_code: int) -> ft.TextStyle:
        return ft.TextStyle(
            size=FontSize.HUGE,
            weight=ft.FontWeight.BOLD,
            color=_status_color(status_code),
        )


class ResponseTabsStyle:
    CONTENT_PADDING: Final = ft.Padding.only(top=Spacing.MD)


class ResponseBodyStyle:
    SPACING: Final = Spacing.SM
    TEXT: Final = _MONO_TEXT
    TOKENS: Final = {
        TokenKind.KEY: ft.TextStyle(color=Palette.JSON_KEY),
        TokenKind.STRING: ft.TextStyle(color=Palette.JSON_STRING),
        TokenKind.VALUE: ft.TextStyle(color=Palette.JSON_VALUE),
        TokenKind.PLAIN: ft.TextStyle(color=Palette.MUTED),
    }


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
    COLOR: Final = Palette.ERROR
    TEXT: Final = ft.TextStyle(size=FontSize.MEDIUM)


class NoticeStyle:
    SPACING: Final = Spacing.SM
    ICON: Final = ft.Icons.INFO_OUTLINE
    ICON_SIZE: Final = 16
    COLOR: Final = Palette.WARNING
    TEXT: Final = ft.TextStyle(size=FontSize.SMALL, color=Palette.WARNING)
