from collections.abc import Callable
from functools import partial

import flet as ft

from core.models import SavedRequest
from ui.components.feedback import Hint, Notice
from ui.components.saved_item import SavedItem
from ui.hooks import memoized
from ui.styles import SavedListStyle


@memoized
@ft.component
def SavedList(
    items: tuple[SavedRequest, ...],
    selected_id: str,
    error: str,
    disabled: bool,
    on_open: Callable[[SavedRequest], None],
    on_delete: Callable[[SavedRequest], None],
) -> ft.Control:
    """Las peticiones guardadas, por nombre."""
    if error:
        return Notice(error)
    if not items:
        return Hint("Guarda una petición para tenerla a mano.")

    return ft.ListView(
        controls=[
            SavedItem(
                saved=item,
                selected=item.id == selected_id,
                on_open=partial(on_open, item),
                on_delete=partial(on_delete, item),
            )
            for item in items
        ],
        spacing=SavedListStyle.SPACING,
        disabled=disabled,
        expand=True,
    )
