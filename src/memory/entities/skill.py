import uuid


class Skill:
    def __init__(self, name: str, id_technical_skill: int = None):
        self.name = name
        self.id_technical_skill = id_technical_skill or uuid.uuid4().int

    def __str__(self):
        return f"Skill(name={self.name}, id_technical_skill={self.id_technical_skill})"

    def to_list(self) -> list:  # Returns a list of the skill's attributes
        return [self.id_technical_skill, self.name]

    @staticmethod
    def headers() -> list[str]:
        return ["Id", "Nom"]
