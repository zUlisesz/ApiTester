from dataclasses import fields

import flet as ft
import pytest

from ui.theme import BRASA, ORQUIDEA, Palette

SCHEMES = {"brasa": BRASA, "orquidea": ORQUIDEA}
# (texto, fondo) que aparecen juntos en la interfaz
PAIRS = [
    ("on_surface", "surface"),
    ("on_surface_variant", "surface_container_low"),
    ("on_primary_fixed_variant", "surface_container_low"),
    ("on_primary", "primary"),
    ("tertiary", "tertiary_container"),
    ("primary", "primary_container"),
    ("secondary_fixed", "secondary_fixed_dim"),
    ("error", "error_container"),
    ("error", "surface_container_low"),
    ("on_secondary_fixed", "surface_container_low"),
    ("secondary", "surface_container_lowest"),
    ("on_secondary_fixed_variant", "surface_container_lowest"),
]


def slot(scheme: ft.ColorScheme, name: str) -> str:
    return str(getattr(scheme, name) or "")


def luminance(color: str) -> float:
    channels = [int(color[start : start + 2], 16) / 255 for start in (1, 3, 5)]
    red, green, blue = (
        value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
        for value in channels
    )
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


@pytest.mark.parametrize("scheme", SCHEMES.values(), ids=SCHEMES.keys())
def test_every_role_has_its_color(scheme: ft.ColorScheme) -> None:
    names = {field.name.replace("_", ""): field.name for field in fields(scheme)}
    roles = {key: value for key, value in vars(Palette).items() if key.isupper()}
    missing = [role for role, value in roles.items() if not slot(scheme, names[value])]
    assert missing == []


@pytest.mark.parametrize("scheme", SCHEMES.values(), ids=SCHEMES.keys())
@pytest.mark.parametrize(("text", "background"), PAIRS)
def test_text_is_readable(scheme: ft.ColorScheme, text: str, background: str) -> None:
    lights = sorted(luminance(slot(scheme, name)) for name in (text, background))
    assert (lights[1] + 0.05) / (lights[0] + 0.05) >= 4.5
