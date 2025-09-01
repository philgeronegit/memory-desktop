from memory.entities.user import User
from memory.repositories.user_repository import UserRepository


class UserManager:
    def __init__(self):
        self.user_repository = UserRepository()

    def login(self, username: str, password: str):
        user, access_token = self.user_repository.login(username, password)
        return user, access_token

    def read_all(self, filter_type: str = "all", filter_text: str = ""):
        return self.user_repository.read_all(
            filter_type=filter_type, filter_text=filter_text
        )

    def modify(self, user: User):
        self.user_repository.modify(user)

    def change_password(self, user_id: int, password: str):
        self.user_repository.change_password(user_id, password)

    def delete(self, user_id: int):
        self.user_repository.delete(user_id)

    def insert(self, user: User):
        self.user_repository.insert(user)
