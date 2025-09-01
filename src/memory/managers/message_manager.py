from memory.repositories.message_repository import MessageRepository


class MessageManager:
    def __init__(self):
        self.message_repository = MessageRepository()

    def read_all(self):
        return self.message_repository.read_all()

    def modify(self, message):
        self.message_repository.modify(message)

    def delete(self, message_id):
        self.message_repository.delete(message_id)

    def insert(self, message):
        self.message_repository.insert(message)
