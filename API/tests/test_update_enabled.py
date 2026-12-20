import requests

from configs import BASE_URL, UPDATE_ENABLED_ENDPOINT


def test_get_update_enabled():
    url = f"{BASE_URL}{UPDATE_ENABLED_ENDPOINT}"
    response = requests.get(url, timeout=5)

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")

    data = response.json()
    assert isinstance(data, dict)
    assert "is_update_enabled" in data
    assert isinstance(data["is_update_enabled"], bool)
