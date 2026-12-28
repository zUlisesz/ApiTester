from typing import Final

import flet as ft

from ui.styles import ThemeToggleStyle

_NEXT: Final = {
    ft.ThemeMode.SYSTEM: ft.ThemeMode.LIGHT,
    ft.ThemeMode.LIGHT: ft.ThemeMode.DARK,
    ft.ThemeMode.DARK: ft.ThemeMode.SYSTEM,
}
_LABELS: Final = {
    ft.ThemeMode.SYSTEM: "Tema: automático",
    ft.ThemeMode.LIGHT: "Tema: claro",
    ft.ThemeMode.DARK: "Tema: oscuro",
}


@ft.component
def ThemeToggle() -> ft.Control:
    """Pasa entre el tema del sistema, claro y oscuro."""
    mode, set_mode = ft.use_state(ft.ThemeMode.SYSTEM)

    def toggle() -> None:
        next_mode = _NEXT[mode]
        page = ft.context.page
        page.theme_mode = next_mode
        page.update()
        set_mode(next_mode)

    return ft.TextButton(
        content=_LABELS[mode],
        icon=ThemeToggleStyle.ICONS[mode],
        on_click=toggle,
        tooltip="Cambiar tema",
        style=ThemeToggleStyle.BUTTON,
    )
