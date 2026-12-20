import uuid
from dataclasses import asdict

import pytest
import requests
from configuration import API_BASE_URL
from example import response


def test_registration_success(new_user):
    payload = asdict(new_user)
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert "token" in body
    assert len(body["token"]) > 0


def test_registration_email_failure():
    unique_email = f"test_{uuid.uuid4().hex[:6]}gmail.com"
    payload = {
        "username": unique_email,
        "password": "Aa123456!"
    }
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    body = response.json()
    assert "username" in response.json()["message"]
    assert body["status"] == 400
    assert body["error"] == "Bad Request"

@pytest.mark.parametrize(
    "field,bad_value",
    [
        pytest.param("username", "testgmail.com", id="username"),
        pytest.param("password", "asdfghjqwe", id="password1"),
        pytest.param("password", "Password1234", id="password2"),
        pytest.param("password", "test$", id="password3"),
    ]
)

def test_registration_invalid_value(new_user, field, bad_value):
    payload = asdict(new_user)
    payload[field] = bad_value

    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    assert response.json()["message"]


def registration_with_empty_field(new_user, empty_field,bad_value):
    payload = asdict(new_user)
    del payload[empty_field]

    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    assert empty_field in response.json()["message"]

def test_registration_with_duplicate_user(new_user):
    payload = asdict(new_user)
    first_response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert first_response.status_code == 200

    second_response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert second_response.status_code == 409
    assert "User already exists" in second_response.json()["message"]
    assert second_response.json()["status"] == 409
    assert second_response.json()["error"] == "Conflict"
    assert second_response.json()["path"] == "/v1/user/registration/usernamepassword"

