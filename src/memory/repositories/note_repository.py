import pandas as pd
import requests

from memory.entities.note import Note
from memory.repositories.abstract_repository import AbstractRepository


class NoteRepository(AbstractRepository):
    def __init__(self):
        self.url = self.base_url + "/note"

    def read_all(self):
        try:
            headers = self.get_auth_headers()
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()  # Raise an error for bad responses
            data = response.json()
            notes = []
            for item in data:
                note = Note(
                    title=item.get("title"),
                    content=item.get("content"),
                    id_note=item.get("id_note"),
                )
                notes.append(note)
            dataFrame = pd.DataFrame(
                [note.to_list() for note in notes], columns=Note.headers()
            )
            return dataFrame
        except requests.exceptions.RequestException as e:
            print(f"Error fetching notes from API: {e}")

    def insert(self, note: Note):
        try:
            headers = self.get_auth_headers()
            response = requests.post(
                self.url,
                json={
                    "id": note.id_note,
                    "title": note.title,
                    "content": note.content,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error inserting note: {e}")

    def modify(self, note: Note):
        try:
            headers = self.get_auth_headers()
            response = requests.put(
                f"{self.url}/{note.id_note}",
                json={
                    "id": note.id_note,
                    "title": note.title,
                    "content": note.content,
                },
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error modifying note: {e}")

    def delete(self, note_id: int):
        try:
            headers = self.get_auth_headers()
            response = requests.delete(f"{self.url}/{note_id}", headers=headers)
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error deleting note: {e}")
