from dataclasses import asdict

import pytest
import requests

from configuration import API_BASE_URL


def delete_created_for_test(response,auth_headers):
    if response.status_code == 200:
        created_id = response.json()["message"].split(": ")[1]
        requests.delete(f"{API_BASE_URL}/v1/contacts/{created_id}",headers=auth_headers)

@pytest.mark.xfail(reason="BUG: API accepts contact without email")
def test_add_contact_without_email(auth_headers, contact_data):
    payload = asdict(contact_data)
    del payload["email"]
    response = requests.post(
        f"{API_BASE_URL}/v1/contacts", json=payload, headers=auth_headers
    )

    assert response.status_code == 400
    delete_created_for_test(response, auth_headers)
