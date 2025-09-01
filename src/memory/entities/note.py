import uuid


class Note:
    def __init__(self, title: str, content: str, id_note: int = None):
        self.title = title
        self.content = content
        self.id_note = id_note or uuid.uuid4().int

    def __str__(self):
        return (
            f"Note(title={self.title}, content={self.content}, id_note={self.id_note})"
        )

    def to_list(self) -> list:  # Returns a list of the note's attributes
        return [self.id_note, self.title, self.content]

    @staticmethod
    def headers() -> list[str]:
        return ["Id", "Titre", "Contenu"]
