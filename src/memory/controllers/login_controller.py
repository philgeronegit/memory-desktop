import bcrypt
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QDialog, QMessageBox

from memory.entities.user import User
from memory.managers.user_manager import UserManager
from memory.utils.selection import get_selected_indexes
from memory.utils.viewport import update_viewport
from memory.views.login_dialog import LoginDialog
from memory.views.table_model import TableModel
from memory.views.ui import MemoryView


class LoginController:
    def __init__(self, user_manager: UserManager, view: MemoryView):
        self.view = view
        self.user_manager = user_manager
        self.access_token = None
        self.selected_user = None

    def set_access_token(self, access_token: str):
        """Set the access token for authenticated requests"""
        self.user_manager.user_repository.set_access_token(access_token)

    def read_all(self):
        df = self.user_manager.read_all()
        self.users_model = TableModel(df)
        print(f"Empty {df.empty}")
        update_viewport(self.view.users_table, self.users_model)

    def get_selected_user(self, users_model) -> dict:
        """Get the selected user from the table"""
        indexes = get_selected_indexes(self.view.users_table)
        if indexes is None:
            return (None, None)

        selected_user = (None, None)

        for index in indexes:
            if index.isValid():
                row = index.row()
                role = Qt.ItemDataRole.DisplayRole

                users_model = users_model
                id = users_model.data(users_model.index(row, 0), role)
                nom = users_model.data(users_model.index(row, 1), role)
                selected_user = (id, nom)

                break

        return selected_user

    def change_password(self, users_model):
        dialog = LoginDialog()
        dialog.setWindowTitle("Changer le mot de passe")
        id, name = self.get_selected_user(users_model)
        if id is None:
            QMessageBox.information(
                self.view, "Utilisateur", "Veuillez sélectionner un utilisateur"
            )
            return

        dialog.populate_fields(name)
        response = dialog.exec()
        if response == QDialog.Accepted:
            data = dialog.get_data()
            password = data["password"]
            print(f"Changing password for user {name} with id {id}")
            print(f"New password: {password}")
            if len(password) == 0:
                QMessageBox.information(
                    self.view, "Utilisateur", "Veuillez entrer un mot de passe"
                )
                return
            self.user_manager.change_password(id, password)
            self.read_all()

    def login(self, debug: bool = False) -> tuple[User, str]:
        if debug:
            print("Debug mode is ON")
            username = "admin"
            password = "1234"
            user, access_token = self.user_manager.login(username, password)
            print(f"Login attempt with username: {username} and password: {password}")
            print(f"User found: {user}")
            print(f"Access token received: {access_token}")

            if user is None:
                QMessageBox.information(
                    self.view,
                    "Utilisateur",
                    "Nom d'utilisateur ou mot de passe incorrect",
                )
                return

            # Store the access token
            self.set_access_token(access_token)
            self.login_as_user(user)

            return user, access_token
            return

        dialog = LoginDialog()
        response = dialog.exec()
        if response == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            username = data["name"]
            password = data["password"]

            user, access_token = self.user_manager.login(username, password)
            print(f"Login attempt with username: {username} and password: {password}")
            print(f"User found: {user}")
            print(f"Access token received: {access_token}")

            if user is None:
                QMessageBox.information(
                    self.view,
                    "Utilisateur",
                    "Nom d'utilisateur ou mot de passe incorrect",
                )
                return

            # Store the access token
            self.set_access_token(access_token)
            self.login_as_user(user)

            return user, access_token

            # users_df = users_model.raw_data
            # print(f"Login attempt with username: {username} and password: {password}")
            # print(f"Users DataFrame:\n{users_df}")
            # print(f"DataFrame columns: {users_df.columns.tolist()}")
            # print(f"DataFrame shape: {users_df.shape}")
            # # Default admin user if no users are present
            # if users_df.empty and (username == "Admin") and (password == "Admin"):
            #     user = User(
            #         username,
            #         "admin@gmail.com",
            #         "",
            #         "Admin",
            #         is_admin=True,
            #     )
            #     self.login_as_user(user)
            #     return

            # if len(username) == 0 or len(password) == 0:
            #     QMessageBox.information(
            #         self.view,
            #         "Utilisateur",
            #         "Veuillez entrer un nom d'utilisateur et un mot de passe",
            #     )
            #     return

            # user = users_df[users_df["Nom"] == username]
            # if user.empty:
            #     QMessageBox.information(
            #         self.view, "Utilisateur", "Utilisateur non trouvé"
            #     )
            # else:
            #     hashed_password = user.iloc[0]["Mot de passe"]
            #     if len(hashed_password) > 0 and not bcrypt.checkpw(
            #         password.encode("utf-8"), hashed_password.encode("utf-8")
            #     ):
            #         QMessageBox.information(
            #             self.view,
            #             "Utilisateur",
            #             "Mot de passe incorrect",
            #         )
            #     else:
            #         iloc_user = user.iloc[0]
            #         user = User(
            #             iloc_user["Nom"],
            #             iloc_user["Email"],
            #             iloc_user["Avatar URL"],
            #             iloc_user["Rôle"],
            #             id_user=iloc_user["Id"],
            #             is_admin=iloc_user["Admin"],
            #         )
            #         self.login_as_user(user)

    def get_user_role(self, user: User) -> str:
        """Get the role of the user"""
        return "Admin" if user.is_admin else "Utilisateur"

    def login_as_user(self, user: User):
        """Login as a user"""
        if user is not None:
            self.view.statusBar().showMessage(
                f"Connecté en tant que {user.username} ({self.get_user_role(user)})"
            )
            self.view.setWindowTitle(
                f"Memory - Connecté en tant que : {user.username} ({self.get_user_role(user)})"
            )
        self.selected_user = user
        self.view.update_user_actions(user)

    def logout(self):
        """Logout the user"""
        self.access_token = None  # Clear the access token
        # Clear the access token from the user repository as well
        self.user_manager.user_repository.set_access_token(None)
        self.view.statusBar().showMessage("Déconnecté")
        self.view.setWindowTitle("Memory")
        self.selected_user = None
        self.view.update_user_actions(None)
