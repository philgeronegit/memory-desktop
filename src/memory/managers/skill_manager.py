from memory.repositories.skill_repository import SkillRepository


class SkillManager:
    def __init__(self):
        self.skill_repository = SkillRepository()

    def read_all(self):
        return self.skill_repository.read_all()

    def modify(self, role):
        self.skill_repository.modify(role)

    def delete(self, role_id):
        self.skill_repository.delete(role_id)

    def insert(self, role):
        self.skill_repository.insert(role)
