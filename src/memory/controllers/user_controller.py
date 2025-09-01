from PyQt6.QtCore import Qt

from memory.controllers.role_controller import RoleController
from memory.controllers.skill_controller import SkillController
from memory.entities.user import User
from memory.managers.user_manager import UserManager
from memory.utils.constants import BY_ROLE_USERS
from memory.utils.selection import get_selected_indexes
from memory.utils.viewport import update_viewport
from memory.views.dialog_manager import DialogManager
from memory.views.table_model import TableModel


class UserController:
    def __init__(
        self,
        user_manager: UserManager,
        view,
        role_controller: RoleController,
        skill_controller: SkillController,
        dialog_manager: DialogManager,
    ):
        self.filter_type = "all"
        self.filter_text = ""
        self.selected_role_id = None
        self.users_model = None
        self.user_manager = user_manager
        self.view = view
        self.dialog_manager = dialog_manager

        self.role_controller = role_controller
        self.skill_controller = skill_controller

        self.selected_user = None

    def set_access_token(self, access_token: str):
        """Set the access token for authenticated requests"""
        self.user_manager.user_repository.set_access_token(access_token)

    def show_users_count(self):
        length = 0
        if self.users_model is not None:
            length = self.users_model.rowCount(1)
            self.view.statusBar().showMessage(f"Nombre d'utilisateurs : {length}")

    def read_all(self, filter_type: str = None, filter_text: str = ""):
        type = filter_type or self.filter_type
        print(f"Type {type} filter text {filter_text}")
        df = self.user_manager.read_all(filter_type=type, filter_text=filter_text)
        self.users_model = TableModel(df)
        print(f"Empty {df.empty}")
        update_viewport(self.view.users_table, self.users_model)

    def filter_change(self, type: str):
        self.filter_type = type
        if type == BY_ROLE_USERS and self.selected_role_id is not None:
            self.read_all(type, self.selected_role_id)
        else:
            self.read_all()

    def perform_search(self, search_text: str):
        self.read_all(filter_type="search", filter_text=search_text)

    def roles_combo_box_changed(self, index: int):
        """Handle changes in the roles combo box"""
        id = self.view.roles_combo_box.itemData(index)
        self.selected_role_id = id
        if self.filter_type == BY_ROLE_USERS:
            self.read_all(filter_type="role", filter_text=id)

    def add(self):
        """Add a new user to the list"""
        new_user = self.dialog_manager.add_user(self.role_controller.roles_model)
        if new_user is None:
            return

        self.user_manager.insert(new_user)
        self.read_all()

    def modify(self):
        """Modify a user from the list"""
        user = self.get_selected_user()
        if user is None:
            return

        existing_user = self.dialog_manager.modify_user(
            user, self.role_controller.roles_model
        )
        if existing_user is None:
            return
        self.user_manager.modify(existing_user)
        self.read_all()

    def delete(self):
        """Delete a user from the list"""
        user = self.get_selected_user()
        if user is None:
            return

        to_delete = self.dialog_manager.delete_user(user)
        if not to_delete:
            return
        self.user_manager.delete(user.id_user)
        self.read_all()

    def find_user(self, id: int) -> User | None:
        """Find a user by id"""
        user_df = self.users_model.raw_data[self.users_model.raw_data["id_user"] == id]
        if user_df.empty:
            return None

        name = user_df["nom"].values[0]
        email = user_df["email"].values[0]
        password = user_df["password"].values[0]
        is_admin = user_df["is_admin"].values[0]
        user = User(
            name,
            email,
            password,
            id=id,
            is_admin=is_admin,
        )
        return user

    def get_selected_user(self) -> dict:
        """Get the selected user from the table"""
        indexes = get_selected_indexes(self.view.users_table)
        if indexes is None:
            return None

        self.selected_user = None

        for index in indexes:
            if index.isValid():
                row = index.row()
                role = Qt.ItemDataRole.DisplayRole

                users_model = self.users_model
                id = users_model.data(users_model.index(row, 0), role)
                name = users_model.data(users_model.index(row, 1), role)
                email = users_model.data(users_model.index(row, 2), role)
                role = users_model.data(users_model.index(row, 3), role)
                avatar_url = users_model.data(users_model.index(row, 4), role)
                is_admin = users_model.data(users_model.index(row, 5), role)
                self.selected_user = User(
                    name,
                    email,
                    avatar_url,
                    id_role=0,  # Default role, can be changed later
                    role_name=role,  # Default role name, can be changed later
                    id_user=id,
                    is_admin=is_admin,
                )
                break

        return self.selected_user

    def set_selected_user(self, row: int) -> User | None:
        print(f"set_selected_user Row {row}")
        role = Qt.ItemDataRole.DisplayRole

        users_model = self.users_model
        id = users_model.data(users_model.index(row, 0), role)
        name = users_model.data(users_model.index(row, 1), role)
        email = users_model.data(users_model.index(row, 2), role)
        role = users_model.data(users_model.index(row, 3), role)
        avatar_url = users_model.data(users_model.index(row, 4), role)
        is_admin = users_model.data(users_model.index(row, 5), role)

        self.selected_user = self.create_user(
            name,
            email,
            avatar_url,
            role_name=role,
            id_user=int(id),
            is_admin=is_admin,
        )

    def create_user(
        self,
        username: str,
        email: str,
        avatar_url: str,
        role_name: str,
        id_user: int = None,
        is_admin: bool = False,
    ) -> User:
        return User(
            username=username,
            email=email,
            avatar_url=avatar_url,
            role_name=role_name,
            id_user=id_user,
            is_admin=is_admin,
        )

    def show_user_info(self):
        """Show the user info dialog"""
        user = self.get_selected_user()
        if user is None:
            return

        self.dialog_manager.show_user_info(
            user,
            self.role_controller.roles_model,
            self.skill_controller.skills_model,
        )
