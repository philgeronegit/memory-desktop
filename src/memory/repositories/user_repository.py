import pandas as pd
import requests

from memory.entities.user import User
from memory.repositories.abstract_repository import AbstractRepository


class UserRepository(AbstractRepository):
    def __init__(self):
        self.url = self.base_url + "/user"

    def login(self, username: str, password: str):
        try:
            url = self.base_url + "/login"
            headers = self.get_auth_headers()
            response = requests.post(
                url, json={"username": username, "password": password}, headers=headers
            )
            response.raise_for_status()  # Raise an error for bad responses
            data = response.json()
            print(f"Login response: {data}")
            user = User(
                username=data.get("username"),
                email=data.get("email"),
                avatar_url=data.get("avatar_url"),
                role_name=data.get("role_name", ""),
                id_role=data.get("id_role"),
                id_user=data.get("id_user"),
                is_admin=data.get("is_admin", False),
            )
            # Return both user and access token
            access_token = data.get("access_token")
            return user, access_token
        except requests.exceptions.RequestException as e:
            print(f"Error during login request: {e}")
            return None, None

    def read_all(self, filter_type="all", filter_text=""):
        print(f"Read all users filter_type: {filter_type}, filter_text: {filter_text}")
        try:
            headers = self.get_auth_headers()
            query_string = f"?search={filter_text}&search_type={filter_type}"
            response = requests.get(self.url + query_string, headers=headers)
            response.raise_for_status()  # Raise an error for bad responses
            data = response.json()
            users = []
            for item in data:
                user = User(
                    username=item.get("username"),
                    email=item.get("email"),
                    avatar_url=item.get("avatar_url"),
                    role_name=item.get("role_name", ""),
                    id_role=item.get("id_role"),
                    id_user=item.get("id_user"),
                    is_admin=item.get("is_admin", False),
                    created_at=item.get("created_at", None),
                    password=item.get("password", None),
                )
                users.append(user)
            dataFrame = pd.DataFrame(
                [user.to_list() for user in users], columns=User.headers()
            )
            return dataFrame
        except requests.exceptions.RequestException as e:
            print(f"Error fetching users from API: {e}")

    def insert(self, user: User):
        try:
            headers = self.get_auth_headers()
            response = requests.post(
                self.url,
                json={
                    "id": user.id_user,
                    "username": user.username,
                    "email": user.email,
                    "avatar_url": user.avatar_url,
                    "is_admin": user.is_admin,
                    "id_role": user.id_role,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
            data = response.json()
            user.id_user = data.get("id_user", user.id_user)  # Update id
            print(f"User {user.username} inserted with id {user.id_user}")
        except requests.exceptions.RequestException as e:
            print(f"Error inserting user: {e}")

    def modify(self, user: User):
        try:
            headers = self.get_auth_headers()
            response = requests.put(
                f"{self.url}/{user.id_user}",
                json={
                    "id": user.id_user,
                    "username": user.username,
                    "email": user.email,
                    "avatar_url": user.avatar_url,
                    "is_admin": user.is_admin,
                    "id_role": user.id_role,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error modifying user: {e}")

    def change_password(self, user_id: int, password: str):
        try:
            headers = self.get_auth_headers()
            response = requests.put(
                f"{self.base_url}/login/{user_id}",
                json={
                    "password": password,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error modifying user password: {e}")

    def delete(self, user_id: int):
        try:
            headers = self.get_auth_headers()
            response = requests.delete(f"{self.url}/{user_id}", headers=headers)
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error deleting user: {e}")
