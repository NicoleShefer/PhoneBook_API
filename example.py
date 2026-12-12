import requests

from configuration import TEST_USER_EMAIL, TEST_USER_PASSWORD, API_BASE_URL

payload = {
    "username": TEST_USER_EMAIL,
    "password": TEST_USER_PASSWORD, }

response = requests.post(
    f"{API_BASE_URL}/v1/user/login/usernamepassword",
    json=payload
)
print("Status code:", response.status_code)
print("Content type:", response.headers['content-type'])
print("Response.txt is a raw string:", len(response.text))
body = response.json()
print("Response.json", list(body.keys()))
