"""Atajos de teclado."""

from typing import Final

import flet as ft

from state.workspace import Workspace

_ENTER_KEYS: Final = frozenset({"Enter", "Numpad Enter"})


def is_send_shortcut(
    key: str,
    meta: bool,
    ctrl: bool,
) -> bool:
    """Cmd+Enter en macOS; Ctrl+Enter en el resto."""
    return key in _ENTER_KEYS and (meta or ctrl)


def bind(
    page: ft.Page,
    workspace: Workspace,
) -> None:
    async def on_key(event: ft.KeyboardEvent) -> None:
        if is_send_shortcut(event.key, event.meta, event.ctrl):
            await workspace.send_from_shortcut()

    page.on_keyboard_event = on_key
