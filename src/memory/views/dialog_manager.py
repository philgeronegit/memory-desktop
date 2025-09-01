from email.mime import text

from PyQt6.QtWidgets import QDialog, QMessageBox

from memory.entities.message import Message
from memory.entities.note import Note
from memory.entities.role import Role
from memory.entities.skill import Skill
from memory.entities.user import User
from memory.views.message_dialog import MessageDialog
from memory.views.note_dialog import NoteDialog
from memory.views.role_dialog import RoleDialog
from memory.views.skill_dialog import SkillDialog
from memory.views.table_model import TableModel
from memory.views.user_dialog import UserDialog
from memory.views.user_info import UserInfo


class DialogManager:
    def __init__(self, view):
        self.view = view

    def add_skill(self):
        dialog = SkillDialog()
        dialog.populate_fields(None)
        response = dialog.exec()
        if response == QDialog.Accepted:
            data = dialog.get_data()
            return Skill(
                data["name"],
            )
        return None

    def add_user(self, roles: TableModel) -> User | None:
        dialog = UserDialog(roles)
        dialog.populate_fields(None)
        response = dialog.exec()
        if response == QDialog.Accepted:
            data = dialog.get_data()
            return User(
                data["name"],
                data["email"],
                data["avatar_url"],
                data["role_name"],
                is_admin=data["is_admin"],
                password=data["password"],
            )
        return None

    def add_role(self) -> Role | None:
        dialog = RoleDialog()
        dialog.populate_fields(None)
        response = dialog.exec()
        if response == QDialog.Accepted:
            data = dialog.get_data()
            return Role(
                name=data["name"],
                role=data["name"],
            )
        return None

    def add_note(self) -> Note | None:
        dialog = NoteDialog()
        dialog.populate_fields(None)
        response = dialog.exec()
        if response == QDialog.Accepted:
            data = dialog.get_data()
            return Note(
                title=data["title"],
                content=data["content"],
            )
        return None

    def add_message(self, roles: TableModel) -> Message | None:
        dialog = MessageDialog(roles)
        dialog.populate_fields(None)
        response = dialog.exec()
        if response == QDialog.Accepted:
            data = dialog.get_data()
            return Message(
                text=data["text"],
                read_at=data["read_at"],
            )
        return None

    def modify_user(self, user: User, roles: TableModel) -> User | None:
        dialog = UserDialog(roles)
        dialog.populate_fields(user)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_data()
            return User(
                data["name"],
                data["email"],
                data["avatar_url"],
                data["role_name"],
                id_role=data["role_id"],
                id_user=user.id_user,
            )
        return None

    def modify_role(self, role: Role) -> Role | None:
        dialog = RoleDialog()
        dialog.populate_fields(role)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_data()
            return Role(
                name=data["name"],
                description=data["description"],
                id_role=role.id_role,
            )
        return None

    def modify_skill(self, skill: Skill) -> Skill | None:
        dialog = SkillDialog()
        dialog.populate_fields(skill)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_data()
            return Skill(
                name=data["name"],
                id_technical_skill=skill.id_technical_skill,
            )
        return None

    def modify_note(self, note):
        dialog = NoteDialog()
        dialog.populate_fields(note)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_data()
            return Note(
                title=data["title"],
                content=data["content"],
                id_note=note.id_note,
            )
        return None

    def modify_message(self, message: Message, users: TableModel) -> Message | None:
        dialog = MessageDialog(users)
        dialog.populate_fields(message)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_data()
            return Message(
                text=data["text"],
                read_at=data["read_at"],
                id_message=message.id_message,
            )
        return None

    def delete_user(self, user: User):
        button = QMessageBox.question(
            self.view,
            "Supprimer utilisateur",
            f"Etes-vous sûr de vouloir supprimer l'utilisateur {user.username} ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if button == QMessageBox.StandardButton.Yes:
            return True
        return False

    def delete_role(self, role: Role):
        button = QMessageBox.question(
            self.view,
            "Supprimer rôle",
            f"Etes-vous sûr de vouloir supprimer le rôle {role.name} ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if button == QMessageBox.StandardButton.Yes:
            return True
        return False

    def delete_skill(self, skill: Skill):
        button = QMessageBox.question(
            self.view,
            "Supprimer compétence",
            f"Etes-vous sûr de vouloir supprimer la compétence {skill.name} ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if button == QMessageBox.StandardButton.Yes:
            return True
        return False

    def delete_note(self, note: Note):
        button = QMessageBox.question(
            self.view,
            "Supprimer note",
            f"Etes-vous sûr de vouloir supprimer la note {note.title} ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if button == QMessageBox.StandardButton.Yes:
            return True
        return False

    def delete_message(self, message: Message):
        button = QMessageBox.question(
            self.view,
            "Supprimer message",
            f"Etes-vous sûr de vouloir supprimer le message {message.text} ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if button == QMessageBox.StandardButton.Yes:
            return True
        return False

    def show_message(self, title: str, message: str):
        QMessageBox.information(self.view, title, message)
        QMessageBox.information(self.view, title, message)

    def show_user_info(self, user: User, roles, skills):
        dialog = UserInfo(roles, skills)
        dialog.populate_fields(user)
        dialog.exec()

    def show_note_info(self, note: Note):
        dialog = NoteInfo()
        dialog.populate_fields(note)
        dialog.exec()

    def show_role_info(self, role: Role):
        dialog = RoleInfo()
        dialog.populate_fields(role)
        dialog.exec()

    def show_skill_info(self, skill: Skill):
        dialog = SkillInfo()
        dialog.populate_fields(skill)
        dialog.exec()
