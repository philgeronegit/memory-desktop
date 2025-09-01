from datetime import datetime

import pandas as pd
import requests

from memory.entities.message import Message
from memory.repositories.abstract_repository import AbstractRepository


class MessageRepository(AbstractRepository):
    def __init__(self):
        self.url = self.base_url + "/message"

    def read_all(self):
        try:
            headers = self.get_auth_headers()
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()  # Raise an error for bad responses
            data = response.json()
            messages = []
            for item in data:
                read_at = None
                if item.get("read_at"):
                    read_at = datetime.fromisoformat(item.get("read_at"))

                message = Message(
                    text=item.get("text"),
                    read_at=read_at,
                    id_message=item.get("id_message"),
                    id_users=item.get("id_users"),
                    users=item.get("users"),
                )
                messages.append(message)
            dataFrame = pd.DataFrame(
                [message.to_list() for message in messages], columns=Message.headers()
            )
            return dataFrame
        except requests.exceptions.RequestException as e:
            print(f"Error fetching messages from API: {e}")

    def insert(self, message: Message):
        try:
            headers = self.get_auth_headers()
            payload = {
                "id": message.id_message,
                "text": message.text,
            }
            if message.read_at:
                payload["read_at"] = message.read_at.isoformat()

            response = requests.post(
                self.url,
                json=payload,
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error inserting message: {e}")

    def modify(self, message: Message):
        try:
            headers = self.get_auth_headers()
            payload = {
                "id": message.id_message,
                "text": message.text,
            }
            if message.read_at:
                payload["read_at"] = message.read_at

            response = requests.put(
                self.url + "/" + str(message.id_message),
                json=payload,
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error modifying message: {e}")

    def delete(self, message_id: int):
        try:
            headers = self.get_auth_headers()
            response = requests.delete(
                self.url + "/" + str(message_id),
                headers=headers,
            )
            response.raise_for_status()  # Raise an error for HTTP errors
        except requests.exceptions.RequestException as e:
            print(f"Error deleting message: {e}")
