"""Valores de diseño comunes: colores, espacios, radios y tipografías."""

from typing import Final

import flet as ft


class Palette:
    SEED: Final = ft.Colors.INDIGO
    SURFACE: Final = ft.Colors.SURFACE_CONTAINER_LOW
    BORDER: Final = ft.Colors.OUTLINE_VARIANT
    SELECTED: Final = ft.Colors.SECONDARY_CONTAINER
    MUTED: Final = ft.Colors.ON_SURFACE_VARIANT
    ON_STATUS: Final = ft.Colors.WHITE
    GREEN: Final = ft.Colors.GREEN_700
    BLUE: Final = ft.Colors.BLUE_700
    ORANGE: Final = ft.Colors.ORANGE_800
    PURPLE: Final = ft.Colors.PURPLE_400
    RED: Final = ft.Colors.RED_600


class Spacing:
    XS: Final = 4
    SM: Final = 8
    MD: Final = 12
    LG: Final = 16


class Radius:
    SM: Final = 8
    MD: Final = 12


class FontSize:
    TINY: Final = 11
    SMALL: Final = 12
    BODY: Final = 13
    MEDIUM: Final = 14


class Font:
    MONO: Final = "Menlo"
    MONO_FALLBACK: Final = ("Consolas", "DejaVu Sans Mono", "monospace")


class Window:
    WIDTH: Final = 1100
    HEIGHT: Final = 760
    MIN_WIDTH: Final = 800
    MIN_HEIGHT: Final = 600


def apply(page: ft.Page) -> None:
    """Aplica el tema y el tamaño de la ventana."""
    page.theme = ft.Theme(color_scheme_seed=Palette.SEED)
    page.dark_theme = ft.Theme(color_scheme_seed=Palette.SEED)
    page.padding = 0
    page.window.width = Window.WIDTH
    page.window.height = Window.HEIGHT
    page.window.min_width = Window.MIN_WIDTH
    page.window.min_height = Window.MIN_HEIGHT
