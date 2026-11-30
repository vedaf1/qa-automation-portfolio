def test_full_update_booking(api, base_url, created_booking, auth_headers, booking_payload):
    booking_id = created_booking["id"]
    updated = {**booking_payload, "firstname": "Updated", "totalprice": 999}

    response = api.put(
        f"{base_url}/booking/{booking_id}", json=updated, headers=auth_headers, timeout=15
    )
    assert response.status_code == 200
    assert response.json() == updated

    get_resp = api.get(f"{base_url}/booking/{booking_id}", timeout=15)
    assert get_resp.json() == updated


def test_partial_update_only_changes_given_fields(
    api, base_url, created_booking, auth_headers, booking_payload
):
    booking_id = created_booking["id"]

    response = api.patch(
        f"{base_url}/booking/{booking_id}",
        json={"firstname": "Patched"},
        headers=auth_headers,
        timeout=15,
    )
    assert response.status_code == 200
    body = response.json()
    assert body["firstname"] == "Patched"
    assert body["lastname"] == booking_payload["lastname"]
    assert body["totalprice"] == booking_payload["totalprice"]


def test_delete_booking_then_get_returns_404(api, base_url, created_booking, auth_headers):
    booking_id = created_booking["id"]

    delete_resp = api.delete(
        f"{base_url}/booking/{booking_id}", headers=auth_headers, timeout=15
    )
    print("DELETE status:", delete_resp.status_code)
    assert delete_resp.status_code in (200, 201, 204)

    get_resp = api.get(f"{base_url}/booking/{booking_id}", timeout=15)
    assert get_resp.status_code == 404


def test_update_without_token_is_rejected(api, base_url, created_booking, booking_payload):
    booking_id = created_booking["id"]

    response = api.put(
        f"{base_url}/booking/{booking_id}", json=booking_payload, timeout=15
    )
    assert response.status_code == 403


def test_update_with_invalid_token_is_rejected(api, base_url, created_booking, booking_payload):
    booking_id = created_booking["id"]

    response = api.put(
        f"{base_url}/booking/{booking_id}",
        json=booking_payload,
        headers={"Cookie": "token=invalidtoken123"},
        timeout=15,
    )
    assert response.status_code == 403


def test_delete_without_token_is_rejected(api, base_url, created_booking):
    booking_id = created_booking["id"]

    response = api.delete(f"{base_url}/booking/{booking_id}", timeout=15)
    assert response.status_code == 403