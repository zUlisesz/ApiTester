"""Componente raíz: barra lateral, área de trabajo y diálogos."""

import flet as ft

from state.workspace import Workspace
from ui.components.dialog_host import DialogHost
from ui.components.sidebar import Sidebar
from ui.components.workbench import Workbench
from ui.styles import AppStyle


@ft.component
def App(workspace: Workspace) -> ft.Control:
    return ft.Row(
        controls=[
            Sidebar(
                workspace=workspace,
                app=workspace.app,
                library=workspace.library,
                environments=workspace.environments,
            ),
            Workbench(
                app=workspace.app,
                on_save=workspace.open_save_dialog,
            ),
            DialogHost(
                workspace=workspace,
                dialogs=workspace.dialogs,
                environments=workspace.environments,
            ),
        ],
        spacing=AppStyle.SPACING,
        vertical_alignment=ft.CrossAxisAlignment.STRETCH,
        expand=True,
    )
