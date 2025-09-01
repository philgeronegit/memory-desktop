from abc import ABC, abstractmethod


class AbstractRepository(ABC):
    base_url = "http://localhost/memory"
    access_token = None

    def set_access_token(self, access_token: str):
        """Store the access token for authenticated requests"""
        self.access_token = access_token

    def get_auth_headers(self):
        """Get headers with authorization token"""
        if self.access_token:
            return {"Authorization": f"Bearer {self.access_token}"}
        return {}

    @abstractmethod
    def read_all(self, filter_type: str = None, filter_text: str = None):
        pass

    @abstractmethod
    def insert(self, entity):
        pass

    @abstractmethod
    def modify(self, entity):
        pass

    @abstractmethod
    def delete(self, entity):
        pass
