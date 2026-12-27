import flet as ft

from state.app_state import AppState
from state.environment_state import EnvironmentState
from state.library_state import LibraryState
from state.workspace import Workspace
from ui.components.environment_picker import EnvironmentPicker
from ui.components.history_list import HistoryList
from ui.components.new_request_button import NewRequestButton
from ui.components.saved_list import SavedList
from ui.components.theme_toggle import ThemeToggle
from ui.styles import SidebarStyle


@ft.component
def Sidebar(
    workspace: Workspace,
    app: AppState,
    library: LibraryState,
    environments: EnvironmentState,
) -> ft.Control:
    """Entorno, peticiones guardadas, historial y tema."""
    selected_tab, set_selected_tab = ft.use_state(0)

    def select_tab(event: ft.Event[ft.Tabs]) -> None:
        set_selected_tab(event.control.selected_index)

    lists = ft.Tabs(
        length=2,
        selected_index=selected_tab,
        on_change=select_tab,
        expand=True,
        content=ft.Column(
            controls=[
                ft.TabBar(
                    tabs=[
                        ft.Tab(label="Guardados"),
                        ft.Tab(label="Historial"),
                    ],
                ),
                ft.TabBarView(
                    controls=[
                        ft.Container(
                            content=SavedList(
                                items=library.saved,
                                selected_id=app.saved_id,
                                error=library.saved_error,
                                disabled=app.is_sending,
                                on_open=workspace.open_saved,
                                on_delete=workspace.delete_saved,
                            ),
                            padding=SidebarStyle.CONTENT_PADDING,
                        ),
                        ft.Container(
                            content=HistoryList(
                                entries=library.history,
                                error=library.history_error,
                                disabled=app.is_sending,
                                on_open=workspace.open_history,
                                on_clear=workspace.clear_history,
                            ),
                            padding=SidebarStyle.CONTENT_PADDING,
                        ),
                    ],
                    expand=True,
                ),
            ],
            expand=True,
        ),
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                EnvironmentPicker(
                    environments=environments.current,
                    error=environments.error,
                    on_select=environments.select,
                    on_edit=environments.open_editor,
                ),
                NewRequestButton(
                    disabled=app.is_sending,
                    on_click=workspace.new_request,
                ),
                lists,
                ThemeToggle(),
            ],
            spacing=SidebarStyle.SPACING,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            expand=True,
        ),
        width=SidebarStyle.WIDTH,
        padding=SidebarStyle.PADDING,
        bgcolor=SidebarStyle.BGCOLOR,
        border=SidebarStyle.BORDER,
    )
