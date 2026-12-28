from collections.abc import Callable
from datetime import datetime
from typing import Final

import flet as ft

from core.formatting import (
    format_elapsed,
    format_sent_at,
    latency_fraction,
    split_url,
)
from core.models import ErrorKind, HistoryEntry
from ui.components.method_badge import MethodBadge
from ui.styles import HistoryItemStyle

_ERROR_LABELS: Final = {
    ErrorKind.TIMEOUT: "Timeout",
    ErrorKind.SSL: "SSL",
    ErrorKind.CONNECTION: "Sin conexión",
}


@ft.component
def HistoryItem(
    entry: HistoryEntry,
    now: datetime,
    on_open: Callable[[], None],
) -> ft.Control:
    """Un envío: método, ruta y resultado; debajo, hora, latencia y duración."""
    if entry.status_code is not None:
        outcome = str(entry.status_code)
        color = HistoryItemStyle.status_color(entry.status_code)
    else:
        kind = entry.error_kind or ErrorKind.UNKNOWN
        outcome = _ERROR_LABELS.get(kind, "Error")
        color = HistoryItemStyle.ERROR_COLOR

    _, path = split_url(entry.spec.url)
    result: list[ft.Control] = [
        ft.Text(
            format_sent_at(entry.sent_at, now),
            style=HistoryItemStyle.DETAILS_TEXT,
            width=HistoryItemStyle.TIME_WIDTH,
        )
    ]
    if entry.elapsed_ms is not None:
        result += [
            ft.ProgressBar(
                value=latency_fraction(entry.elapsed_ms),
                bar_height=HistoryItemStyle.BAR_HEIGHT,
                border_radius=HistoryItemStyle.BAR_RADIUS,
                color=HistoryItemStyle.latency_color(entry.elapsed_ms),
                bgcolor=HistoryItemStyle.BAR_BGCOLOR,
                expand=True,
            ),
            ft.Text(
                format_elapsed(entry.elapsed_ms),
                style=HistoryItemStyle.DETAILS_TEXT,
                width=HistoryItemStyle.ELAPSED_WIDTH,
                text_align=ft.TextAlign.RIGHT,
            ),
        ]

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        MethodBadge(entry.spec.method),
                        ft.Text(
                            path,
                            style=HistoryItemStyle.URL_TEXT,
                            max_lines=1,
                            overflow=ft.TextOverflow.ELLIPSIS,
                            expand=True,
                        ),
                        ft.Text(
                            outcome,
                            style=HistoryItemStyle.outcome_text(color),
                        ),
                    ],
                    spacing=HistoryItemStyle.ROW_SPACING,
                ),
                ft.Row(
                    controls=result,
                    spacing=HistoryItemStyle.ROW_SPACING,
                ),
            ],
            spacing=HistoryItemStyle.SPACING,
            tight=True,
        ),
        padding=HistoryItemStyle.PADDING,
        border_radius=HistoryItemStyle.RADIUS,
        ink=True,
        on_click=on_open,
        tooltip=entry.spec.url,
    )
