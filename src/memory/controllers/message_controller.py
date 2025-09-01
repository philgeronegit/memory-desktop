from PyQt6.QtCore import Qt

from memory.controllers.role_controller import RoleController
from memory.entities.message import Message
from memory.managers.message_manager import MessageManager
from memory.utils.selection import get_selected_indexes
from memory.utils.viewport import update_viewport
from memory.views.table_model import TableModel


class MessageController:
    def __init__(self, view, role_controller: RoleController, dialog_manager):
        self.messages_model = None
        self.message_manager = MessageManager()
        self.view = view
        self.role_controller = role_controller
        self.dialog_manager = dialog_manager

    def set_access_token(self, access_token: str):
        """Set the access token for authenticated requests"""
        self.message_manager.message_repository.set_access_token(access_token)

    def read_all(self):
        df = self.message_manager.read_all()
        self.messages_model = TableModel(df)
        self.update_viewport_messages()

    def add(self):
        """Add a new message to the list"""
        new_message = self.dialog_manager.add_message(self.role_controller.roles_model)
        if new_message is None:
            return
        self.message_manager.insert(new_message)
        self.read_all()

    def modify(self):
        """Modify a message from the list"""
        message = self.get_selected_message()
        if message is None:
            return

        existing_message = self.dialog_manager.modify_message(
            message, self.role_controller.roles_model
        )
        if existing_message is None:
            return
        self.message_manager.modify(existing_message)
        self.read_all()

    def delete(self):
        """Delete a message from the list"""
        message = self.get_selected_message()
        if message is None:
            return
        self.message_manager.delete(message.id_message)
        self.read_all()

    def get_selected_message(self) -> Message:
        """Get the selected message"""
        indexes = get_selected_indexes(self.view.messages_table)
        if indexes is None:
            return None

        selected_message = None

        for index in indexes:
            if index.isValid():
                row = index.row()
                message = Qt.ItemDataRole.DisplayRole

                id = self.messages_model.data(
                    self.messages_model.index(row, 0), message
                )
                content = self.messages_model.data(
                    self.messages_model.index(row, 1), message
                )
                read_at = self.messages_model.data(
                    self.messages_model.index(row, 2), message
                )
                selected_message = Message(content, read_at, id)
                break

        return selected_message

    def update_viewport_messages(self):
        """Update the viewport for messages"""
        update_viewport(self.view.messages_table, self.messages_model)
