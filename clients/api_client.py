import requests
from config.config import BASE_URL, API_KEY

class APIClient:

    def __init__(self):
        self.headers = {
            "Content-Type": "application/json",
            "x-api-key": API_KEY
        }

    def get_users(self):
        return requests.get(f"{BASE_URL}/users", headers=self.headers)

    def get_user(self, user_id):
        return requests.get(f"{BASE_URL}/users/{user_id}", headers=self.headers)

    def create_user(self, payload):
        return requests.post(f"{BASE_URL}/users", json=payload, headers=self.headers)

    def login(self, payload):
        return requests.post(f"{BASE_URL}/login", json=payload, headers=self.headers)