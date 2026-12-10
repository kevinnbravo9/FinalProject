import pytest


@pytest.fixture
def second_auth_headers(client):
    response = client.post(
        "/register",
        json={
            "username": "seconduser",
            "email": "second@example.com",
            "password": "SecondPassword123"
        }
    )

    assert response.status_code == 201

    login = client.post(
        "/login",
        data={
            "username": "seconduser",
            "password": "SecondPassword123"
        }
    )

    assert login.status_code == 200

    token = login.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def first_calculation(client, auth_headers):
    response = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": "addition",
            "operands": [10, 5]
        }
    )

    assert response.status_code == 201

    return response.json()


def test_users_have_separate_calculations(
    client, auth_headers, second_auth_headers,
    first_calculation
):
    second = client.post(
        "/calculations",
        headers=second_auth_headers,
        json={
            "operation": "multiplication",
            "operands": [8, 5]
        }
    )

    assert second.status_code == 201

    first_history = client.get(
        "/calculations",
        headers=auth_headers
    )

    second_history = client.get(
        "/calculations",
        headers=second_auth_headers
    )

    assert first_history.status_code == 200
    assert second_history.status_code == 200

    assert len(first_history.json()) == 1
    assert len(second_history.json()) == 1

    assert first_history.json()[0]["id"] == first_calculation["id"]
    assert second_history.json()[0]["id"] == second.json()["id"]

    assert first_history.json()[0]["user_id"] != (
        second_history.json()[0]["user_id"]
    )


def test_cannot_read_another_users_calculation(
    client, second_auth_headers, first_calculation
):
    calculation_id = first_calculation["id"]

    response = client.get(
        f"/calculations/{calculation_id}",
        headers=second_auth_headers
    )

    assert response.status_code == 404


def test_cannot_edit_another_users_calculation(
    client, auth_headers, second_auth_headers,
    first_calculation
):
    calculation_id = first_calculation["id"]

    response = client.put(
        f"/calculations/{calculation_id}",
        headers=second_auth_headers,
        json={
            "operation": "multiplication",
            "operands": [100, 100]
        }
    )

    assert response.status_code == 404

    original = client.get(
        f"/calculations/{calculation_id}",
        headers=auth_headers
    )

    assert original.status_code == 200
    assert original.json()["operation"] == "addition"
    assert original.json()["result"] == 15


def test_cannot_delete_another_users_calculation(
    client, auth_headers, second_auth_headers,
    first_calculation
):
    calculation_id = first_calculation["id"]

    response = client.delete(
        f"/calculations/{calculation_id}",
        headers=second_auth_headers
    )

    assert response.status_code == 404

    original = client.get(
        f"/calculations/{calculation_id}",
        headers=auth_headers
    )

    assert original.status_code == 200
    assert original.json()["result"] == 15


def test_calculation_owner_cannot_be_overridden(
    client, auth_headers, second_auth_headers
):
    first_user = client.get(
        "/users/me",
        headers=auth_headers
    )

    second_user = client.get(
        "/users/me",
        headers=second_auth_headers
    )

    assert first_user.status_code == 200
    assert second_user.status_code == 200

    response = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": "addition",
            "operands": [10, 5],
            "user_id": second_user.json()["id"]
        }
    )

    assert response.status_code == 201
    assert response.json()["user_id"] == first_user.json()["id"]

    second_history = client.get(
        "/calculations",
        headers=second_auth_headers
    )

    assert second_history.status_code == 200
    assert second_history.json() == []


@pytest.mark.parametrize(
    "method, endpoint, payload",
    [
        ("GET", "/calculations", None),
        ("GET", "/calculations/1", None),
        (
            "POST",
            "/calculations",
            {"operation": "addition", "operands": [10, 5]}
        ),
        (
            "PUT",
            "/calculations/1",
            {"operation": "addition", "operands": [10, 5]}
        ),
        ("DELETE", "/calculations/1", None),
        ("GET", "/reports/usage", None),
    ]
)
def test_endpoints_require_authentication(
    client, method, endpoint, payload
):
    response = client.request(
        method,
        endpoint,
        json=payload
    )

    assert response.status_code == 401


def test_invalid_token_cannot_access_calculations(client):
    response = client.get(
        "/calculations",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401


def test_old_token_cannot_access_calculations(
    client, auth_headers, registered_user
):
    response = client.put(
        "/users/me/password",
        headers=auth_headers,
        json={
            "current_password": registered_user["password"],
            "new_password": "NewPassword123"
        }
    )

    assert response.status_code == 200

    history = client.get(
        "/calculations",
        headers=auth_headers
    )

    assert history.status_code == 401
