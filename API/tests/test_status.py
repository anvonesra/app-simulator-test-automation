import requests
import pytest

from configs import (
    BASE_URL,
    STATUS_ENDPOINT,
    STATUS_SUCCESS_MESSAGE,
    STATUS_CASES,
    INVALID_STATUS_PAYLOADS,
)


@pytest.mark.parametrize("status_value, expected_status", STATUS_CASES)
def test_api_status_positive(status_value, expected_status):
    url = f"{BASE_URL}{STATUS_ENDPOINT}"

    post_response = requests.post(url, json={"status": status_value}, timeout=5)
    assert post_response.status_code == 200
    assert post_response.json()["message"] == STATUS_SUCCESS_MESSAGE

    get_response = requests.get(url, timeout=5)
    assert get_response.status_code == 200

    data = get_response.json()
    assert data["status"] == expected_status, (
        f"status={status_value}: ожидалось {expected_status}, получено {data['status']}"
    )


@pytest.mark.parametrize("payload", INVALID_STATUS_PAYLOADS)
def test_api_status_invalid_payload(payload):
    url = f"{BASE_URL}{STATUS_ENDPOINT}"
    response = requests.post(url, json=payload, timeout=5)

    assert response.status_code == 422
    data = response.json()
    print(data)
    assert "detail" in data
    assert isinstance(data["detail"], list)
