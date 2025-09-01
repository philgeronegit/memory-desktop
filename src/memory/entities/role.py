import uuid


class Role:
    def __init__(self, name: str, role: str, id_role: int = None):
        self.name = name
        self.role = role
        self.id_role = id_role or uuid.uuid4().int

    def __str__(self):
        return f"Role(name={self.name}, role={self.role}, id_role={self.id_role})"

    def to_list(self) -> list:  # Returns a list of the role's attributes
        return [self.id_role, self.name, self.role]

    @staticmethod
    def headers() -> list[str]:
        return ["Id", "Nom", "Rôle"]
