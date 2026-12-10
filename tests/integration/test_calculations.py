import pytest

from app.models.calculation import Calculation


@pytest.fixture
def saved_calculation(client, auth_headers):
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


def test_browse_empty_calculations(client, auth_headers):
    response = client.get(
        "/calculations",
        headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.parametrize(
    "operation, operands, expected",
    [
        ("addition", [10, 5], 15),
        ("subtraction", [20, 8], 12),
        ("multiplication", [6, 7], 42),
        ("division", [20, 4], 5),
        ("exponentiation", [2, 5], 32),
        ("modulus", [17, 5], 2),
    ]
)
def test_add_calculation(
    client, auth_headers, operation, operands, expected
):
    response = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": operation,
            "operands": operands
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["operation"] == operation
    assert data["operands"] == operands
    assert data["result"] == expected
    assert "id" in data
    assert "user_id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_calculation_persistence(
    db_session, saved_calculation
):
    db_session.expire_all()

    calculation = db_session.get(
        Calculation,
        saved_calculation["id"]
    )

    assert calculation is not None
    assert calculation.operation == "addition"
    assert calculation.operands == [10, 5]
    assert calculation.result == 15


def test_browse_saved_calculations(
    client, auth_headers, saved_calculation
):
    second = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": "multiplication",
            "operands": [8, 5]
        }
    )

    assert second.status_code == 201

    response = client.get(
        "/calculations",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2
    assert data[0]["id"] == second.json()["id"]
    assert data[1]["id"] == saved_calculation["id"]


def test_read_calculation(
    client, auth_headers, saved_calculation
):
    calculation_id = saved_calculation["id"]

    response = client.get(
        f"/calculations/{calculation_id}",
        headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json()["id"] == calculation_id
    assert response.json()["operation"] == "addition"
    assert response.json()["result"] == 15


def test_read_nonexistent_calculation(client, auth_headers):
    response = client.get(
        "/calculations/999999",
        headers=auth_headers
    )

    assert response.status_code == 404


def test_edit_calculation(
    client, auth_headers, saved_calculation
):
    calculation_id = saved_calculation["id"]

    response = client.put(
        f"/calculations/{calculation_id}",
        headers=auth_headers,
        json={
            "operation": "multiplication",
            "operands": [8, 5]
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == calculation_id
    assert data["operation"] == "multiplication"
    assert data["operands"] == [8, 5]
    assert data["result"] == 40
    assert data["user_id"] == saved_calculation["user_id"]
    assert data["created_at"] == saved_calculation["created_at"]

    updated = client.get(
        f"/calculations/{calculation_id}",
        headers=auth_headers
    )

    assert updated.status_code == 200
    assert updated.json()["result"] == 40


def test_edit_nonexistent_calculation(client, auth_headers):
    response = client.put(
        "/calculations/999999",
        headers=auth_headers,
        json={
            "operation": "addition",
            "operands": [5, 5]
        }
    )

    assert response.status_code == 404


def test_delete_calculation(
    client, auth_headers, saved_calculation, db_session
):
    calculation_id = saved_calculation["id"]

    response = client.delete(
        f"/calculations/{calculation_id}",
        headers=auth_headers
    )

    assert response.status_code == 204
    assert response.content == b""

    read_response = client.get(
        f"/calculations/{calculation_id}",
        headers=auth_headers
    )

    assert read_response.status_code == 404

    db_session.expire_all()

    assert db_session.get(Calculation, calculation_id) is None


def test_delete_nonexistent_calculation(client, auth_headers):
    response = client.delete(
        "/calculations/999999",
        headers=auth_headers
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "operation, operands",
    [
        ("division", [10, 0]),
        ("modulus", [10, 0]),
        ("exponentiation", [0, -1]),
        ("exponentiation", [-4, 0.5]),
        ("exponentiation", [1e308, 2]),
        ("multiplication", [1e308, 1e308]),
    ]
)
def test_invalid_mathematical_calculation(
    client, auth_headers, operation, operands
):
    response = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": operation,
            "operands": operands
        }
    )

    assert response.status_code == 400

    history = client.get(
        "/calculations",
        headers=auth_headers
    )

    assert history.status_code == 200
    assert history.json() == []


@pytest.mark.parametrize(
    "payload",
    [
        {"operation": "invalid", "operands": [10, 5]},
        {"operation": "addition", "operands": []},
        {"operation": "addition", "operands": [10]},
        {"operation": "addition", "operands": [1, 2, 3]},
        {"operation": "addition", "operands": ["abc", 5]},
        {"operation": "addition", "operands": [None, 5]},
        {"operation": "addition"},
        {"operands": [10, 5]},
    ]
)
def test_invalid_calculation_payload(
    client, auth_headers, payload
):
    response = client.post(
        "/calculations",
        headers=auth_headers,
        json=payload
    )

    assert response.status_code == 422


def test_invalid_edit_preserves_calculation(
    client, auth_headers, saved_calculation
):
    calculation_id = saved_calculation["id"]

    response = client.put(
        f"/calculations/{calculation_id}",
        headers=auth_headers,
        json={
            "operation": "division",
            "operands": [10, 0]
        }
    )

    assert response.status_code == 400

    original = client.get(
        f"/calculations/{calculation_id}",
        headers=auth_headers
    )

    assert original.status_code == 200
    assert original.json()["operation"] == "addition"
    assert original.json()["operands"] == [10, 5]
    assert original.json()["result"] == 15


def test_invalid_edit_payload(
    client, auth_headers, saved_calculation
):
    calculation_id = saved_calculation["id"]

    response = client.put(
        f"/calculations/{calculation_id}",
        headers=auth_headers,
        json={
            "operation": "invalid",
            "operands": [10, 5]
        }
    )

    assert response.status_code == 422


def test_decimal_calculation(client, auth_headers):
    response = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": "addition",
            "operands": [0.1, 0.2]
        }
    )

    assert response.status_code == 201
    assert response.json()["result"] == pytest.approx(0.3)


def test_negative_calculation(client, auth_headers):
    response = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": "multiplication",
            "operands": [-4, 5]
        }
    )

    assert response.status_code == 201
    assert response.json()["result"] == -20


def test_zero_calculation(client, auth_headers):
    response = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": "multiplication",
            "operands": [10, 0]
        }
    )

    assert response.status_code == 201
    assert response.json()["result"] == 0
