"""Operaciones sobre las filas clave/valor de params, headers y formulario."""

from collections.abc import Callable

from core.models import KeyValue

Rows = tuple[KeyValue, ...]
RowEdit = Callable[[KeyValue], KeyValue]
RowsEdit = Callable[[Rows], Rows]


def edit_row(
    rows: Rows,
    index: int,
    edit: RowEdit,
) -> Rows:
    """Aplica `edit` a la fila `index`; si aún no existe, parte de una en blanco."""
    row = rows[index] if index < len(rows) else KeyValue()
    return (*rows[:index], edit(row), *rows[index + 1 :])


def remove_row(
    rows: Rows,
    index: int,
) -> Rows:
    return (*rows[:index], *rows[index + 1 :])


def count_active(rows: Rows) -> int:
    """Cuántas filas se van a enviar."""
    return sum(1 for row in rows if row.enabled and row.key.strip())
