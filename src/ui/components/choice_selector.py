from collections.abc import Callable, Mapping
from enum import StrEnum

import flet as ft

from ui.styles import ChoiceSelectorStyle


@ft.component
def ChoiceSelector[Choice: StrEnum](
    labels: Mapping[Choice, str],
    selected: Choice,
    on_change: Callable[[Choice], None],
) -> ft.Control:
    """Botones para elegir una sola opción de un enum."""

    def select(event: ft.Event[ft.SegmentedButton]) -> None:
        on_change(type(selected)(event.control.selected[0]))

    # La fila evita que los botones se estiren a todo el ancho de la columna
    return ft.Row(
        controls=[
            ft.SegmentedButton(
                segments=[
                    ft.Segment(value=choice.value, label=ft.Text(label))
                    for choice, label in labels.items()
                ],
                selected=[selected.value],
                show_selected_icon=False,
                on_change=select,
                style=ChoiceSelectorStyle.BUTTON,
            )
        ],
        scroll=ft.ScrollMode.AUTO,
    )
