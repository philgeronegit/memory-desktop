from memory.repositories.note_repository import NoteRepository


class NoteManager:
    def __init__(self):
        self.note_repository = NoteRepository()

    def read_all(self):
        return self.note_repository.read_all()

    def modify(self, note):
        self.note_repository.modify(note)

    def delete(self, note_id):
        self.note_repository.delete(note_id)

    def insert(self, note):
        self.note_repository.insert(note)
