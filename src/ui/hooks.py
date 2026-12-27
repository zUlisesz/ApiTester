"""Hooks propios de la interfaz."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import cast

import flet as ft

ChangeHandler = Callable[[ft.Event[ft.TextField]], None]


def memoized[**P, R](component: Callable[P, R]) -> Callable[P, R]:
    """`ft.memo` con tipos: no repinta el componente si recibe lo mismo."""
    return cast(Callable[P, R], ft.memo(component))  # type: ignore[no-untyped-call]


@dataclass
class _FieldMemory:
    """Lo que un campo recuerda entre repintados."""

    shown: str  # el texto que ya tiene en pantalla
    on_type: Callable[[str], None]  # el manejador del último repintado
    version: int = 0  # sube cuando hay que crear el campo de nuevo


def use_text_field(
    value: str,
    on_type: Callable[[str], None],
    build: Callable[[ChangeHandler], ft.TextField],
    look: Sequence[object] = (),
) -> ft.TextField:
    """Crea un campo de texto que no se reescribe mientras tecleas en él.

    Si cada repintado reenviara el texto, uno que llegara con retraso borraría
    lo recién escrito. Por eso se reutiliza el mismo control y solo se crea otro
    cuando el texto cambia desde fuera (formatear, borrar una fila) o cuando
    cambia algo de `look` (etiqueta, pista). En `look` no debe ir nada que
    cambie mientras se escribe.
    """
    memory = ft.use_memo(lambda: _FieldMemory(value, on_type), [])
    memory.on_type = on_type
    if value != memory.shown:
        memory.shown = value
        memory.version += 1

    def change(event: ft.Event[ft.TextField]) -> None:
        # event.data y no event.control.value: ese control puede ir atrasado
        memory.shown = str(event.data or "")
        memory.on_type(memory.shown)

    return ft.use_memo(lambda: build(change), [memory.version, *look])
