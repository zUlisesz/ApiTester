"""Qué diálogo está abierto y con qué datos.

El editor de entornos no está aquí: está abierto cuando EnvironmentState tiene
un borrador.
"""

from collections.abc import Callable
from dataclasses import dataclass

import flet as ft


@dataclass(frozen=True, slots=True)
class Confirmation:
    """Una pregunta antes de hacer algo que borra o descarta datos."""

    title: str
    message: str
    action: str  # texto del botón que confirma
    on_confirm: Callable[[], None]


@ft.observable
@dataclass(eq=False)
class DialogState:
    confirmation: Confirmation | None = None
    save_name: str | None = None  # None: el diálogo de guardar está cerrado
    save_target: str = ""  # id de la petición guardada que se puede actualizar
    save_error: str = ""

    def open_save(
        self,
        name: str,
        target: str,
    ) -> None:
        self.save_target = target
        self.save_error = ""
        self.save_name = name

    def set_save_name(
        self,
        name: str,
    ) -> None:
        self.save_name = name
        self.save_error = ""  # lo escrito puede haber corregido el problema

    def close_save(self) -> None:
        self.save_name = None

    def close_confirmation(self) -> None:
        self.confirmation = None
