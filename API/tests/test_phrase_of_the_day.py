import requests
import pytest

from configs import BASE_URL, PHRASE_ENDPOINT


def test_get_phrase_of_the_day():
    url = f"{BASE_URL}{PHRASE_ENDPOINT}"
    response = requests.get(url, timeout=5)

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")

    data = response.json()
    assert isinstance(data, dict)
    assert "phrase_of_the_day" in data
    assert isinstance(data["phrase_of_the_day"], str)
    assert data["phrase_of_the_day"].strip() != ""


@pytest.mark.xfail(
    reason="Известный баг: /api/phrase-of-the-day возвращает новую случайную фразу при каждом запросе, "
           "хотя по названию должна быть стабильной в течение дня"
)
def test_phrase_of_the_day_is_stable():
    url = f"{BASE_URL}{PHRASE_ENDPOINT}"
    first = requests.get(url, timeout=5).json()
    second = requests.get(url, timeout=5).json()

    assert first["phrase_of_the_day"] == second["phrase_of_the_day"]
