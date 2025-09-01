from PyQt6.QtCore import Qt

from memory.entities.note import Note
from memory.managers.note_manager import NoteManager
from memory.utils.selection import get_selected_indexes
from memory.utils.viewport import update_viewport
from memory.views.table_model import TableModel


class NoteController:
    def __init__(self, view, dialog_manager):
        self.notes_model = None
        self.note_manager = NoteManager()
        self.view = view
        self.dialog_manager = dialog_manager

    def set_access_token(self, access_token: str):
        """Set the access token for authenticated requests"""
        self.note_manager.note_repository.set_access_token(access_token)

    def read_all(self):
        df = self.note_manager.read_all()
        self.notes_model = TableModel(df)
        self.update_viewport_notes()

    def add(self):
        """Add a new note to the list"""
        new_note = self.dialog_manager.add_note()
        if new_note is None:
            return
        self.note_manager.insert(new_note)
        self.read_all()

    def modify(self):
        """Modify a note from the list"""
        note = self.get_selected_note()
        if note is None:
            return

        existing_note = self.dialog_manager.modify_note(note)
        if existing_note is None:
            return
        self.note_manager.modify(existing_note)
        self.read_all()

    def delete(self):
        """Delete a note from the list"""
        note = self.get_selected_note()
        if note is None:
            return

        to_delete = self.dialog_manager.delete_note(note)
        if not to_delete:
            return
        self.note_manager.delete(note.id)
        self.read_all()

    def find_note(self, id: int) -> Note | None:
        """Find a note by id"""
        role_df = self.notes_model.raw_data[self.notes_model.raw_data["id"] == id]
        if role_df.empty:
            return None
        note = Note(
            role_df["content"].values[0],
            id,
        )
        return note

    def get_selected_note(self) -> dict:
        """Get the selected note from the table"""
        indexes = get_selected_indexes(self.view.notes_table)
        if indexes is None:
            return None

        selected_note = None

        for index in indexes:
            if index.isValid():
                row = index.row()
                note = Qt.ItemDataRole.DisplayRole

                id = self.notes_model.data(self.notes_model.index(row, 0), note)
                title = self.notes_model.data(self.notes_model.index(row, 1), note)
                content = self.notes_model.data(self.notes_model.index(row, 2), note)
                selected_note = Note(title, content, id)
                break

        return selected_note

    def update_viewport_notes(self):
        update_viewport(self.view.notes_table, self.notes_model)
