import requests

from configs import BASE_URL, LOGS_ENDPOINT


def test_get_logs():
    url = f"{BASE_URL}{LOGS_ENDPOINT}"
    response = requests.get(url, timeout=5)

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("text/plain")
    assert isinstance(response.text, str)
    assert response.text.strip() != ""
