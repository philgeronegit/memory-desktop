from PyQt6.QtCore import Qt

from memory.entities.role import Role
from memory.managers.role_manager import RoleManager
from memory.utils.selection import get_selected_indexes
from memory.utils.viewport import update_viewport
from memory.views.table_model import TableModel


class RoleController:
    def __init__(self, view, dialog_manager):
        self.roles_model = None
        self.role_manager = RoleManager()
        self.view = view
        self.dialog_manager = dialog_manager

    def set_access_token(self, access_token: str):
        """Set the access token for authenticated requests"""
        self.role_manager.role_repository.set_access_token(access_token)

    def read_all(self):
        df = self.role_manager.read_all()
        self.roles_model = TableModel(df)
        self.update_viewport_roles()

    def add(self):
        """Add a new role to the list"""
        new_role = self.dialog_manager.add_role()
        if new_role is None:
            return
        self.role_manager.insert(new_role)
        self.read_all()

    def modify(self):
        """Modify a role from the list"""
        role = self.get_selected_role()
        if role is None:
            return

        existing_role = self.dialog_manager.modify_role(role)
        if existing_role is None:
            return
        self.role_manager.modify(existing_role)
        self.read_all()

    def delete(self):
        """Delete a role from the list"""
        role = self.get_selected_role()
        if role is None:
            return

        to_delete = self.dialog_manager.delete_role(role)
        if not to_delete:
            return
        self.role_manager.delete(role.id)
        self.read_all()

    def find_role(self, id: int) -> Role | None:
        """Find a role by id"""
        role_df = self.roles_model.raw_data[self.roles_model.raw_data["id_roles"] == id]
        if role_df.empty:
            return None
        role = Role(
            role_df["nom"].values[0],
            id,
        )
        return role

    def get_selected_role(self) -> dict:
        """Get the selected role from the table"""
        indexes = get_selected_indexes(self.view.roles_table)
        if indexes is None:
            return None

        selected_role = None

        for index in indexes:
            if index.isValid():
                row = index.row()
                role = Qt.ItemDataRole.DisplayRole

                id = self.roles_model.data(self.roles_model.index(row, 0), role)
                nom = self.roles_model.data(self.roles_model.index(row, 1), role)
                selected_role = Role(nom, id)
                break

        return selected_role

    def update_viewport_roles(self):
        update_viewport(self.view.roles_table, self.roles_model)
