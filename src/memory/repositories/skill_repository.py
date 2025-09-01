import pandas as pd
import requests

from memory.entities.skill import Skill
from memory.repositories.abstract_repository import AbstractRepository


class SkillRepository(AbstractRepository):
    def __init__(self):
        self.url = self.base_url + "/technical-skill"

    def read_all(self):
        try:
            headers = self.get_auth_headers()
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()  # Raise an error for bad responses
            data = response.json()
            skills = []
            for item in data:
                skill = Skill(
                    name=item.get("name"),
                    id_technical_skill=item.get("id_technical_skill"),
                )
                skills.append(skill)
            dataFrame = pd.DataFrame(
                [skill.to_list() for skill in skills], columns=Skill.headers()
            )
            return dataFrame
        except requests.exceptions.RequestException as e:
            print(f"Error fetching skills from API: {e}")

    def insert(self, skill: Skill):
        try:
            headers = self.get_auth_headers()
            response = requests.post(
                self.url,
                json={
                    "id": skill.id_technical_skill,
                    "name": skill.name,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error inserting skill: {e}")

    def modify(self, skill: Skill):
        try:
            headers = self.get_auth_headers()
            response = requests.put(
                f"{self.url}/{skill.id_technical_skill}",
                json={
                    "id": skill.id_technical_skill,
                    "name": skill.name,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error modifying skill: {e}")

    def delete(self, skill_id: int):
        try:
            headers = self.get_auth_headers()
            response = requests.delete(f"{self.url}/{skill_id}", headers=headers)
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error deleting skill: {e}")
