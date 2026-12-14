import uuid
from dataclasses import asdict
import requests
from configuration import API_BASE_URL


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


