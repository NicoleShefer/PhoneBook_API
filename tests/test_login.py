from dataclasses import asdict
import pytest
import requests
from configuration import TEST_USER_EMAIL, TEST_USER_PASSWORD, API_BASE_URL
from models.user import User

def test_login_with_valid_data():
    user = User(
        username=TEST_USER_EMAIL,
        password=TEST_USER_PASSWORD
    )
    payload = asdict(user)
    response = requests.post(
        f"{API_BASE_URL}/v1/user/login/usernamepassword",
        json=payload
    )
    assert response.status_code == 200

    body = response.json()
    assert "token" in body
    assert len(body["token"]) > 0
    assert "application/json" in response.headers["Content-Type"]

def test_login_with_unregistered_user(new_user):
    payload = asdict(new_user)
    response = requests.post(
        f"{API_BASE_URL}/v1/user/login/usernamepassword",
            json=payload)
    assert response.status_code == 401
    assert "incorrect" in response.json()["message"]
    assert response.json()["error"] == "Unauthorized"

