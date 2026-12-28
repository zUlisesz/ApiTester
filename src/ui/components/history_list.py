from collections.abc import Callable
from datetime import datetime
from functools import partial
from itertools import groupby

import flet as ft

from core.formatting import split_url
from core.models import HistoryEntry
from ui.components.feedback import Hint, Notice
from ui.components.history_item import HistoryItem
from ui.hooks import memoized
from ui.styles import HistoryListStyle


@memoized
@ft.component
def HistoryList(
    entries: tuple[HistoryEntry, ...],
    error: str,
    disabled: bool,
    on_open: Callable[[HistoryEntry], None],
    on_clear: Callable[[], None],
) -> ft.Control:
    """Los envíos, del más reciente al más antiguo."""
    now = datetime.now().astimezone()

    content: ft.Control
    if error:
        content = Notice(error)
    elif not entries:
        content = Hint("Aquí aparecerá lo que envíes.")
    else:
        content = ft.ListView(
            controls=[
                control
                for host, group in groupby(
                    entries, key=lambda entry: split_url(entry.spec.url)[0]
                )
                for control in (
                    ft.Text(
                        host or "(sin servidor)",
                        style=HistoryListStyle.HOST_TEXT,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    *(
                        HistoryItem(
                            entry=entry,
                            now=now,
                            on_open=partial(on_open, entry),
                        )
                        for entry in group
                    ),
                )
            ],
            spacing=HistoryListStyle.SPACING,
            disabled=disabled,
            expand=True,
        )

    return ft.Column(
        controls=[
            ft.Container(content=content, expand=True),
            ft.TextButton(
                content="Borrar historial",
                icon=HistoryListStyle.CLEAR_ICON,
                on_click=on_clear,
                # Con el archivo dañado, borrarlo es la forma de recuperarlo
                disabled=disabled or not (entries or error),
            ),
        ],
        spacing=HistoryListStyle.SPACING,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        expand=True,
    )
