"""Coordina los estados: abrir, guardar y borrar peticiones."""

from dataclasses import dataclass

from core.models import HistoryEntry, RequestSpec, SavedRequest
from state.app_state import AppState
from state.dialog_state import Confirmation, DialogState
from state.environment_state import EnvironmentState
from state.library_state import LibraryState
from storage.json_store import StorageError


@dataclass
class Workspace:
    """No es observable: cada componente recibe el estado que necesita mostrar."""

    app: AppState
    library: LibraryState
    environments: EnvironmentState
    dialogs: DialogState

    @property
    def is_dialog_open(self) -> bool:
        return (
            self.dialogs.confirmation is not None
            or self.dialogs.save_name is not None
            or self.environments.draft is not None
        )

    async def send_from_shortcut(self) -> None:
        # Con un diálogo delante no se envía nada sin querer
        if not self.is_dialog_open:
            await self.app.send()

    def new_request(self) -> None:
        self._open(RequestSpec())

    def open_saved(
        self,
        saved: SavedRequest,
    ) -> None:
        self._open(saved.spec, saved_id=saved.id)

    def open_history(
        self,
        entry: HistoryEntry,
    ) -> None:
        self._open(entry.spec)

    def confirm(self) -> None:
        if (confirmation := self.dialogs.confirmation) is None:
            return
        self.dialogs.close_confirmation()
        confirmation.on_confirm()

    def open_save_dialog(self) -> None:
        current = self.library.find(self.app.saved_id)
        self.dialogs.open_save(
            name=current.name if current else "",
            target=current.id if current else "",
        )

    def save(self) -> None:
        """Actualiza la petición abierta, o crea una si aún no está guardada."""
        self._save(self.dialogs.save_target)

    def save_as_new(self) -> None:
        self._save("")

    def delete_saved(
        self,
        saved: SavedRequest,
    ) -> None:
        def delete() -> None:
            self.library.delete(saved.id)
            if self.app.saved_id == saved.id and not self.library.saved_error:
                self.app.saved_id = ""

        self.dialogs.confirmation = Confirmation(
            title="¿Eliminar la petición?",
            message=f"Se borrará «{saved.name}». No se puede deshacer.",
            action="Eliminar",
            on_confirm=delete,
        )

    def clear_history(self) -> None:
        self.dialogs.confirmation = Confirmation(
            title="¿Borrar el historial?",
            message="Se borrarán todos los envíos anotados. No se puede deshacer.",
            action="Borrar",
            on_confirm=self.library.clear_history,
        )

    def _open(
        self,
        spec: RequestSpec,
        saved_id: str = "",
    ) -> None:
        """Lleva una petición al editor, preguntando si se va a perder algo."""
        if self.app.is_sending:
            return

        def load() -> None:
            self.app.load(spec, saved_id)

        if not self.app.has_unsaved_changes:
            load()
            return
        self.dialogs.confirmation = Confirmation(
            title="¿Descartar los cambios?",
            message="La petición actual tiene cambios sin guardar.",
            action="Descartar",
            on_confirm=load,
        )

    def _save(
        self,
        target: str,
    ) -> None:
        if (name := self.dialogs.save_name) is None:
            return
        try:
            if target:
                saved = self.library.update(SavedRequest(target, name, self.app.spec))
            else:
                saved = self.library.create(name, self.app.spec)
        except StorageError as error:
            self.dialogs.save_error = error.message
        else:
            self.app.mark_saved(saved)
            self.dialogs.close_save()
