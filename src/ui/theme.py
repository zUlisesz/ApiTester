"""Valores de diseño comunes: colores, espacios, radios y tipografías."""

from typing import Final

import flet as ft


class Palette:
    """Roles de color. Cada uno apunta a una ranura del ColorScheme."""

    # Superficies
    BACKGROUND: Final = ft.Colors.SURFACE
    SURFACE: Final = ft.Colors.SURFACE_CONTAINER_LOW
    SURFACE_RESPONSE: Final = ft.Colors.SURFACE_CONTAINER_LOWEST
    BORDER: Final = ft.Colors.OUTLINE_VARIANT
    SELECTED: Final = ft.Colors.SECONDARY_CONTAINER
    # Texto
    TEXT_SOFT: Final = ft.Colors.ON_PRIMARY_FIXED
    MUTED: Final = ft.Colors.ON_SURFACE_VARIANT
    META: Final = ft.Colors.ON_PRIMARY_FIXED_VARIANT
    ON_STATUS: Final = ft.Colors.WHITE
    # Métodos
    GET: Final = ft.Colors.TERTIARY
    GET_TINT: Final = ft.Colors.TERTIARY_CONTAINER
    POST: Final = ft.Colors.PRIMARY
    POST_TINT: Final = ft.Colors.PRIMARY_CONTAINER
    PATCH: Final = ft.Colors.SECONDARY_FIXED
    PATCH_TINT: Final = ft.Colors.SECONDARY_FIXED_DIM
    DELETE: Final = ft.Colors.ERROR
    DELETE_TINT: Final = ft.Colors.ERROR_CONTAINER
    # Estados
    SUCCESS: Final = ft.Colors.TERTIARY
    SUCCESS_SOFT: Final = ft.Colors.ON_SECONDARY_FIXED
    WARNING: Final = ft.Colors.SECONDARY
    ERROR: Final = ft.Colors.ERROR
    # Latencia
    TRACK: Final = ft.Colors.SURFACE_CONTAINER_HIGHEST
    FAST: Final = ft.Colors.TERTIARY_FIXED
    MEDIUM: Final = ft.Colors.TERTIARY_FIXED_DIM
    SLOW: Final = ft.Colors.ON_TERTIARY_FIXED
    # JSON
    JSON_KEY: Final = ft.Colors.SECONDARY
    JSON_STRING: Final = ft.Colors.ON_SECONDARY_FIXED
    JSON_VALUE: Final = ft.Colors.ON_SECONDARY_FIXED_VARIANT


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


# Tema provisional: el aspecto anterior, hasta que cada modo tenga el suyo
CLASSIC: Final = ft.Theme(
    color_scheme_seed=ft.Colors.INDIGO,
    color_scheme=ft.ColorScheme(
        secondary=ft.Colors.ORANGE_800,
        tertiary=ft.Colors.GREEN_700,
        error=ft.Colors.RED_600,
        on_primary_fixed=ft.Colors.BLUE_700,
        secondary_fixed=ft.Colors.PURPLE_400,
    ),
)


def apply(page: ft.Page) -> None:
    """Aplica el tema y el tamaño de la ventana."""
    page.theme = CLASSIC
    page.dark_theme = CLASSIC
    page.padding = 0
    page.window.width = Window.WIDTH
    page.window.height = Window.HEIGHT
    page.window.min_width = Window.MIN_WIDTH
    page.window.min_height = Window.MIN_HEIGHT
