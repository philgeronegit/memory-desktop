from memory.repositories.role_repository import RoleRepository


class RoleManager:
    def __init__(self):
        self.role_repository = RoleRepository()

    def read_all(self):
        return self.role_repository.read_all()

    def modify(self, role):
        self.role_repository.modify(role)

    def delete(self, role_id):
        self.role_repository.delete(role_id)

    def insert(self, role):
        self.role_repository.insert(role)
