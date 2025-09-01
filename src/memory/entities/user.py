import uuid


class User:
    def __init__(
        self,
        username: str,
        email: str,
        avatar_url: str,
        role_name: str,
        created_at: str = None,
        id_role: int = None,
        id_user: int = None,
        is_admin: bool = False,
        password: str = None,
    ):
        self.id_user = id_user or int(uuid.uuid4())
        self.username = username
        self.email = email
        self.avatar_url = avatar_url
        self.id_role = id_role
        self.role_name = role_name
        self.created_at = created_at
        self.is_admin = is_admin
        self.password = password

    def __str__(self):
        return f"""
          User(username={self.username},
          role={self.role_name})
          avatar_url={self.avatar_url},
          is_admin={self.is_admin}
        """

    @staticmethod
    def headers() -> list[str]:
        return [
            "Id",
            "Nom",
            "Email",
            "Rôle",
            "Avatar URL",
            "Admin",
            "Créé le",
            "Mot de passe",
        ]

    def to_list(self) -> list:
        # Returns a list of the user's attributes
        return [
            self.id_user,
            self.username,
            self.email,
            self.role_name,
            self.avatar_url,
            self.is_admin,
            self.created_at,
            self.password,
        ]

    @staticmethod
    def from_list(data):
        # Returns a new User object from a list
        # of data where the first element is the id
        # and the rest are the attributes of the user
        if len(data) != 5:
            raise ValueError("Invalid data")

        return User(data[1], data[2], data[3], data[4])
