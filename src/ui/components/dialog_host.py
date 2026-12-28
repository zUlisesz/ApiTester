import flet as ft

from state.dialog_state import DialogState
from state.environment_state import EnvironmentState
from state.workspace import Workspace
from ui.components.confirm_dialog import confirm_dialog
from ui.components.environments_dialog import environments_dialog
from ui.components.save_dialog import save_dialog


@ft.component
def DialogHost(
    workspace: Workspace,
    dialogs: DialogState,
    environments: EnvironmentState,
) -> ft.Control:
    """Abre y cierra los diálogos según el estado. No ocupa sitio."""
    ft.use_dialog(
        confirm_dialog(
            confirmation=dialogs.confirmation,
            on_confirm=workspace.confirm,
            on_cancel=dialogs.close_confirmation,
        )
        if dialogs.confirmation
        else None
    )
    ft.use_dialog(
        save_dialog(
            name=dialogs.save_name,
            error=dialogs.save_error,
            can_update=bool(dialogs.save_target),
            on_name_change=dialogs.set_save_name,
            on_save=workspace.save,
            on_save_as_new=workspace.save_as_new,
            on_cancel=dialogs.close_save,
        )
        if dialogs.save_name is not None
        else None
    )
    ft.use_dialog(
        environments_dialog(
            environments=environments.draft.environments,
            editing=environments.editing,
            error=environments.draft_error,
            on_edit_index=environments.edit_index,
            on_add=environments.add,
            on_remove=environments.remove,
            on_rename=environments.rename,
            on_variables_edit=environments.edit_variables,
            on_save=environments.save_draft,
            on_cancel=environments.close_editor,
        )
        if environments.draft is not None
        else None
    )
    return ft.Container(visible=False)
