import pytest


def test_login_with_valid_credentials_returns_token(api, base_url):
    response = api.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "password123"},
        timeout=15,
    )
    assert response.status_code == 200
    assert "token" in response.json()


@pytest.mark.parametrize(
    "username, password",
    [
        ("admin", "wrongpassword"),
        ("wronguser", "password123"),
        ("", ""),
    ],
)
def test_login_with_bad_credentials_returns_no_token(api, base_url, username, password):
    response = api.post(
        f"{base_url}/auth",
        json={"username": username, "password": password},
        timeout=15,
    )
    print(username, password, response.status_code, response.json())

    assert "token" not in response.json()