import requests

from config.settings import BASE_URL


class UserClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    def get_user(self, user_id):
        response = self.session.get(
            f"{self.base_url}/users/{user_id}",
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
