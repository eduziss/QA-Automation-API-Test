from clients.api_client import APIClient

client = APIClient()

def test_list_users():

    response = client.get_users()

    assert response.status_code == 200
    assert "data" in response.json()