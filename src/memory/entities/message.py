import uuid
from datetime import datetime


class Message:
    def __init__(
        self,
        text: str,
        read_at: datetime = None,
        id_message: int = None,
        id_users: str = None,
        users: str = None,
    ):
        self.text = text
        self.read_at = read_at
        self.id_message = id_message or uuid.uuid4().int
        self.id_users = id_users
        self.users = users

    def __str__(self):
        return f"Message(text={self.text}, read_at={self.read_at}, id_message={self.id_message}, id_users={self.id_users})"

    def to_list(self) -> list:  # Returns a list of the message's attributes
        return [self.id_message, self.text, self.read_at, self.id_users, self.users]

    @staticmethod
    def headers() -> list[str]:
        return ["Id", "Texte", "Lu le", "Utilisateur ids", "Utilisateurs"]
