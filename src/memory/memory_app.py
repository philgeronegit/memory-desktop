from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QAbstractItemView

from memory.controllers.login_controller import LoginController
from memory.controllers.message_controller import MessageController
from memory.controllers.note_controller import NoteController
from memory.controllers.role_controller import RoleController
from memory.controllers.skill_controller import SkillController
from memory.controllers.user_controller import UserController
from memory.managers.user_manager import UserManager
from memory.utils.selection import get_column_index_by_name
from memory.views.dialog_manager import DialogManager
from memory.views.ui import MemoryView


class MemoryApp:
    def __init__(self, debug: bool = False):
        print(f"Debug mode is {'on' if debug else 'off'}")
        self.view = MemoryView(self, debug)
        self.dialog_manager = DialogManager(self.view)
        user_manager = UserManager()
        self.note_controller = NoteController(self.view, self.dialog_manager)
        self.role_controller = RoleController(self.view, self.dialog_manager)
        self.message_controller = MessageController(
            self.view, self.role_controller, self.dialog_manager
        )
        self.skill_controller = SkillController(self.view, self.dialog_manager)
        self.user_controller = UserController(
            user_manager,
            self.view,
            self.role_controller,
            self.skill_controller,
            self.dialog_manager,
        )
        self.login_controller = LoginController(user_manager, self.view)

        self.controllers = [
            self.role_controller,
            self.skill_controller,
            self.user_controller,
            self.note_controller,
            self.message_controller,
        ]

    def run(self):
        self.setup_ui()

        # show statusbar message
        self.view.connect_signals()
        self.view.show()

    def read_all(self, access_token: str = None):
        """Read all data from the repositories"""
        try:
            for controller in self.controllers:
                controller.set_access_token(access_token)
                controller.read_all()
            self.user_controller.show_users_count()
        except Exception as e:
            print("Impossible de lire les tables {}".format(e))

    def update_toolbar_actions(self):
        """Update the state of toolbar actions based on the selection"""
        has_selection = self.view.users_table.selectionModel().hasSelection()
        is_admin = (
            self.login_controller.selected_user
            and self.login_controller.selected_user.is_admin
        )
        if is_admin:
            self.view.modify_action.setEnabled(has_selection)
            self.view.delete_action.setEnabled(has_selection)

    def setup_table(self, table_view, model, hide_columns=[]):
        table_view.setModel(model)
        table_view.resizeColumnsToContents()
        table_view.setSortingEnabled(True)
        table_view.sortByColumn(1, Qt.SortOrder.AscendingOrder)
        table_view.setColumnHidden(0, True)
        for column in hide_columns:
            index = get_column_index_by_name(model, column)
            table_view.setColumnHidden(index, True)
        table_view.verticalHeader().setVisible(False)
        table_view.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        table_view.selectionModel().selectionChanged.connect(
            table_view.on_selection_changed
        )

    def setup_ui(self):
        if self.user_controller.users_model is not None:
            self.setup_table(
                self.view.users_table,
                self.user_controller.users_model,
                ["Id"],
            )

        if self.role_controller.roles_model is not None:
            self.setup_table(self.view.roles_table, self.role_controller.roles_model)

        if self.skill_controller.skills_model is not None:
            self.setup_table(self.view.skills_table, self.skill_controller.skills_model)

    def delete_selected_item(self, name: str, index: int):
        """Delete the selected item from the table"""
        if name == "users":
            self.user_controller.delete()
        elif name == "roles":
            self.role_controller.delete()
        elif name == "skills":
            self.skill_controller.delete()
        elif name == "notes":
            self.note_controller.delete()
        elif name == "messages":
            self.message_controller.delete()

    def add_item(self, name: str):
        if name == "users":
            self.user_controller.add()
        elif name == "roles":
            self.role_controller.add()
        elif name == "skills":
            self.skill_controller.add()
        elif name == "notes":
            self.note_controller.add()
        elif name == "messages":
            self.message_controller.add()

    def show_selected_item(self, name: str, index: int):
        if name == "users":
            self.user_controller.show_user_info()

    def modify_selected_item(self, name: str, index: int):
        if name == "users":
            self.user_controller.modify()
        elif name == "roles":
            self.role_controller.modify()
        elif name == "skills":
            self.skill_controller.modify()
        elif name == "notes":
            self.note_controller.modify()
        elif name == "messages":
            self.message_controller.modify()

    def change_password(self):
        self.login_controller.change_password(self.user_controller.users_model)
        self.user_controller.read_all()

    def get_column_names(self, model):
        column_names = []
        for column in range(model.columnCount(0)):
            column_name = model.headerData(
                column, Qt.Orientation.Horizontal, Qt.ItemDataRole.DisplayRole
            )
            column_names.append(column_name)
        return column_names
