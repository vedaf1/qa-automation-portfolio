import pytest
import requests


@pytest.fixture(scope="session")
def base_url():
    return "https://restful-booker.herokuapp.com"


@pytest.fixture(scope="session")
def api():
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    yield session
    session.close()


@pytest.fixture
def booking_payload():
    return {
        "firstname": "Veda",
        "lastname": "Test",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-12-01", "checkout": "2026-12-05"},
        "additionalneeds": "Breakfast",
    }

@pytest.fixture(scope="session")
def token(api, base_url):
    response = api.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "password123"},
        timeout=15,
    )
    assert response.status_code == 200
    token = response.json()["token"]
    assert token, "Login did not return a token"
    return token


@pytest.fixture
def auth_headers(token):
    return {"Cookie": f"token={token}"}


@pytest.fixture
def created_booking(api, base_url, booking_payload, auth_headers):
    response = api.post(f"{base_url}/booking", json=booking_payload, timeout=15)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]

    yield {"id": booking_id, "payload": booking_payload}

    api.delete(f"{base_url}/booking/{booking_id}", headers=auth_headers, timeout=15)