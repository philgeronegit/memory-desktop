import pandas as pd
import requests

from memory.entities.role import Role
from memory.repositories.abstract_repository import AbstractRepository


class RoleRepository(AbstractRepository):
    def __init__(self):
        self.url = self.base_url + "/role"

    def read_all(self):
        try:
            headers = self.get_auth_headers()
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()  # Raise an error for bad responses
            data = response.json()
            roles = []
            for item in data:
                role = Role(
                    name=item.get("name"),
                    role=item.get("role"),
                    id_role=item.get("id_role"),
                )
                roles.append(role)
            dataFrame = pd.DataFrame(
                [role.to_list() for role in roles], columns=Role.headers()
            )
            return dataFrame
        except requests.exceptions.RequestException as e:
            print(f"Error fetching roles from API: {e}")

    def insert(self, role: Role):
        try:
            headers = self.get_auth_headers()
            response = requests.post(
                self.url,
                json={
                    "id": role.id_role,
                    "name": role.name,
                    "description": role.description,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error inserting role: {e}")

    def modify(self, role: Role):
        try:
            headers = self.get_auth_headers()
            response = requests.put(
                f"{self.url}/{role.id_role}",
                json={
                    "id": role.id_role,
                    "name": role.name,
                    "description": role.description,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error modifying role: {e}")

    def delete(self, role_id: int):
        try:
            headers = self.get_auth_headers()
            response = requests.delete(f"{self.url}/{role_id}", headers=headers)
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error deleting role: {e}")
