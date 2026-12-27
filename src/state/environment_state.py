"""El entorno en uso y la edición de entornos."""

from collections.abc import Callable
from dataclasses import dataclass, field, replace
from itertools import count

import flet as ft

from core.models import Environment, EnvironmentSet
from core.rows import RowsEdit
from storage.json_store import StorageError
from storage.repositories import EnvironmentRepository


@ft.observable
@dataclass(eq=False)
class EnvironmentState:
    repository: EnvironmentRepository
    current: EnvironmentSet = field(default_factory=EnvironmentSet)  # lo guardado
    draft: EnvironmentSet | None = None  # copia en edición; None: editor cerrado
    editing: int = 0  # posición del entorno que se está editando
    active_index: int | None = None  # el que está en uso, aunque se renombre
    error: str = ""  # no se pudo leer o cambiar el entorno en uso
    draft_error: str = ""  # no se pudo guardar lo editado

    def load(self) -> None:
        try:
            current = self.repository.load()
        except StorageError as error:
            self.error = error.message
        else:
            self.current, self.error = current, ""

    def select(
        self,
        name: str,
    ) -> None:
        """Cambia el entorno en uso y lo guarda."""
        try:
            # Se relee justo antes de guardar para no pisar un archivo dañado
            environments = replace(self.repository.load(), active=name)
            self.repository.save(environments)
        except StorageError as error:
            self.error = error.message
        else:
            self.current, self.error = environments, ""

    def open_editor(self) -> None:
        self.load()
        if self.error:
            return
        names = [environment.name for environment in self.current.environments]
        active = self.current.active
        self.active_index = names.index(active) if active in names else None
        self.editing = self.active_index or 0
        self.draft_error = ""
        self.draft = self.current

    def close_editor(self) -> None:
        self.draft = None
        self.draft_error = ""

    def edit_index(
        self,
        index: int,
    ) -> None:
        self.editing = index

    def add(self) -> None:
        if self.draft is None:
            return
        names = {environment.name for environment in self.draft.environments}
        name = next(
            candidate
            for number in count(1)
            if (candidate := f"Entorno {number}") not in names
        )
        environments = (*self.draft.environments, Environment(name))
        self._set_environments(environments)
        self.editing = len(environments) - 1

    def remove(self) -> None:
        """Quita el entorno en edición; no se guarda hasta `save_draft`."""
        if self.draft is None or not self.draft.environments:
            return
        removed = self.editing
        environments = (
            *self.draft.environments[:removed],
            *self.draft.environments[removed + 1 :],
        )
        if self.active_index == removed:
            self.active_index = None
        elif self.active_index is not None and self.active_index > removed:
            self.active_index -= 1
        self.editing = max(0, min(removed, len(environments) - 1))
        self._set_environments(environments)

    def rename(
        self,
        name: str,
    ) -> None:
        self._edit_current(lambda environment: replace(environment, name=name))

    def edit_variables(
        self,
        edit: RowsEdit,
    ) -> None:
        self._edit_current(
            lambda environment: replace(
                environment,
                variables=edit(environment.variables),
            )
        )

    def save_draft(self) -> None:
        """Guarda lo editado y cierra; si algo falla, sigue abierto con el error."""
        if self.draft is None:
            return
        environments = tuple(
            replace(environment, name=environment.name.strip())
            for environment in self.draft.environments
        )
        # El primer entorno que se crea queda en uso
        index = self.active_index
        if not self.current.environments and environments:
            index = 0
        result = EnvironmentSet(
            environments=environments,
            active="" if index is None else environments[index].name,
        )
        try:
            self.repository.save(result)
        except StorageError as error:
            self.draft_error = error.message
        else:
            self.current, self.draft, self.draft_error = result, None, ""

    def _edit_current(
        self,
        edit: Callable[[Environment], Environment],
    ) -> None:
        if self.draft is None or not self.draft.environments:
            return
        environments = list(self.draft.environments)
        environments[self.editing] = edit(environments[self.editing])
        self._set_environments(tuple(environments))

    def _set_environments(
        self,
        environments: tuple[Environment, ...],
    ) -> None:
        if self.draft is None:
            return
        self.draft = replace(self.draft, environments=environments)
        self.draft_error = ""  # lo editado puede haber corregido el problema
