import json
from clients.api_client import APIClient

client = APIClient()

with open("data/payloads.json") as f:
    data = json.load(f)

def test_login_success():

    response = client.login(data["login_valid"])

    assert response.status_code == 200
    assert "token" in response.json()

def test_login_invalid():

    response = client.login(data["login_invalid"])

    assert response.status_code == 400