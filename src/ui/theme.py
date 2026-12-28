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
    CONTROL_BORDER: Final = ft.Colors.OUTLINE
    SELECTED: Final = ft.Colors.SECONDARY_CONTAINER
    # Texto
    TEXT_SOFT: Final = ft.Colors.ON_PRIMARY_FIXED
    MUTED: Final = ft.Colors.ON_SURFACE_VARIANT
    META: Final = ft.Colors.ON_PRIMARY_FIXED_VARIANT
    ON_STATUS: Final = ft.Colors.ON_PRIMARY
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
    XS: Final = 4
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


BRASA: Final = ft.ColorScheme(
    primary="#FF7A1A",
    on_primary="#0A0A0A",
    primary_container="#331B0B",
    on_primary_container="#FF7A1A",
    secondary="#FF9A4D",
    on_secondary="#0A0A0A",
    secondary_container="#331B0B",
    on_secondary_container="#FF9A4D",
    tertiary="#FFC24B",
    on_tertiary="#0A0A0A",
    tertiary_container="#33270F",
    on_tertiary_container="#FFC24B",
    error="#FF6242",
    on_error="#0A0A0A",
    error_container="#381510",
    on_error_container="#FF6242",
    surface="#0A0A0A",
    on_surface="#F2EFEB",
    on_surface_variant="#A8A29B",
    surface_container_lowest="#0E0D0C",
    surface_container_low="#111110",
    surface_container="#161514",
    surface_container_high="#1B1A18",
    surface_container_highest="#262422",
    surface_bright="#24201C",
    surface_dim="#0A0A0A",
    surface_tint="#0A0A0A",
    outline="#66605A",
    outline_variant="#262422",
    inverse_surface="#F2EFEB",
    on_inverse_surface="#0A0A0A",
    inverse_primary="#8B2BD9",
    on_primary_fixed="#D8D3CD",
    on_primary_fixed_variant="#8F8982",
    secondary_fixed="#FFB694",
    secondary_fixed_dim="#35221A",
    on_secondary_fixed="#FFE2BD",
    on_secondary_fixed_variant="#FFC24B",
    tertiary_fixed="#A87D2E",
    tertiary_fixed_dim="#C96618",
    on_tertiary_fixed="#E04E2E",
)

ORQUIDEA: Final = ft.ColorScheme(
    primary="#8B2BD9",
    on_primary="#FFFFFF",
    primary_container="#F0E0FC",
    on_primary_container="#8B2BD9",
    secondary="#8430C4",
    on_secondary="#FFFFFF",
    secondary_container="#F0E0FC",
    on_secondary_container="#8430C4",
    tertiary="#5A45D0",
    on_tertiary="#FFFFFF",
    tertiary_container="#E6E2FC",
    on_tertiary_container="#5A45D0",
    error="#C20E50",
    on_error="#FFFFFF",
    error_container="#FFDFE9",
    on_error_container="#C20E50",
    surface="#FFFFFF",
    on_surface="#241433",
    on_surface_variant="#65537A",
    surface_container_lowest="#FCF8FE",
    surface_container_low="#F3EAF9",
    surface_container="#FBF7FD",
    surface_container_high="#FFFFFF",
    surface_container_highest="#E2D5ED",
    surface_bright="#FFFFFF",
    surface_dim="#F3EAF9",
    surface_tint="#FFFFFF",
    outline="#C9B5DB",
    outline_variant="#E2D5ED",
    inverse_surface="#241433",
    on_inverse_surface="#FFFFFF",
    inverse_primary="#FF9A4D",
    on_primary_fixed="#43315A",
    on_primary_fixed_variant="#6B5A80",
    secondary_fixed="#A8268F",
    secondary_fixed_dim="#FAE0F4",
    on_secondary_fixed="#3F2A5C",
    on_secondary_fixed_variant="#A8268F",
    tertiary_fixed="#8577E0",
    tertiary_fixed_dim="#A855D6",
    on_tertiary_fixed="#E0447C",
)


def _build(scheme: ft.ColorScheme) -> ft.Theme:
    return ft.Theme(
        color_scheme=scheme,
        scaffold_bgcolor=scheme.surface,
        canvas_color=scheme.surface_container,
    )


def apply(page: ft.Page) -> None:
    """Aplica el tema y el tamaño de la ventana."""
    page.theme = _build(ORQUIDEA)
    page.dark_theme = _build(BRASA)
    page.padding = 0
    page.window.width = Window.WIDTH
    page.window.height = Window.HEIGHT
    page.window.min_width = Window.MIN_WIDTH
    page.window.min_height = Window.MIN_HEIGHT
