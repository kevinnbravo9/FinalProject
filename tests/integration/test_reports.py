import pytest


def add_calculation(client, headers, operation, operands):
    response = client.post(
        "/calculations",
        headers=headers,
        json={
            "operation": operation,
            "operands": operands
        }
    )

    assert response.status_code == 201

    return response.json()


def test_empty_usage_report(client, auth_headers):
    response = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 0
    assert data["most_used_operation"] is None
    assert data["operations"] == {
        "addition": 0,
        "subtraction": 0,
        "multiplication": 0,
        "division": 0,
        "exponentiation": 0,
        "modulus": 0
    }


@pytest.mark.parametrize(
    "operation",
    [
        "addition",
        "subtraction",
        "multiplication",
        "division",
        "exponentiation",
        "modulus"
    ]
)
def test_report_for_each_operation(
    client, auth_headers, operation
):
    add_calculation(
        client, auth_headers, operation, [10, 2]
    )

    response = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 1
    assert data["operations"][operation] == 1
    assert data["most_used_operation"] == operation
    assert sum(data["operations"].values()) == 1


def test_report_multiple_calculations(client, auth_headers):
    add_calculation(
        client, auth_headers, "addition", [10, 5]
    )
    add_calculation(
        client, auth_headers, "addition", [20, 5]
    )
    add_calculation(
        client, auth_headers, "multiplication", [8, 5]
    )

    response = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 3
    assert data["operations"]["addition"] == 2
    assert data["operations"]["multiplication"] == 1
    assert data["most_used_operation"] == "addition"


def test_report_after_edit(client, auth_headers):
    calculation = add_calculation(
        client, auth_headers, "addition", [10, 5]
    )

    response = client.put(
        f"/calculations/{calculation['id']}",
        headers=auth_headers,
        json={
            "operation": "multiplication",
            "operands": [8, 5]
        }
    )

    assert response.status_code == 200

    report = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    assert report.status_code == 200

    data = report.json()

    assert data["total_calculations"] == 1
    assert data["operations"]["addition"] == 0
    assert data["operations"]["multiplication"] == 1
    assert data["most_used_operation"] == "multiplication"


def test_report_after_delete(client, auth_headers):
    calculation = add_calculation(
        client, auth_headers, "addition", [10, 5]
    )

    add_calculation(
        client, auth_headers, "division", [20, 5]
    )

    response = client.delete(
        f"/calculations/{calculation['id']}",
        headers=auth_headers
    )

    assert response.status_code == 204

    report = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    assert report.status_code == 200

    data = report.json()

    assert data["total_calculations"] == 1
    assert data["operations"]["addition"] == 0
    assert data["operations"]["division"] == 1
    assert data["most_used_operation"] == "division"


def test_report_after_deleting_all_calculations(
    client, auth_headers
):
    calculation = add_calculation(
        client, auth_headers, "addition", [10, 5]
    )

    response = client.delete(
        f"/calculations/{calculation['id']}",
        headers=auth_headers
    )

    assert response.status_code == 204

    report = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    assert report.status_code == 200

    data = report.json()

    assert data["total_calculations"] == 0
    assert data["most_used_operation"] is None
    assert all(
        count == 0
        for count in data["operations"].values()
    )


def test_report_excludes_invalid_calculations(
    client, auth_headers
):
    response = client.post(
        "/calculations",
        headers=auth_headers,
        json={
            "operation": "division",
            "operands": [10, 0]
        }
    )

    assert response.status_code == 400

    report = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    assert report.status_code == 200
    assert report.json()["total_calculations"] == 0


def test_report_tied_operations(client, auth_headers):
    add_calculation(
        client, auth_headers, "multiplication", [8, 5]
    )
    add_calculation(
        client, auth_headers, "addition", [10, 5]
    )

    response = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 2
    assert data["operations"]["addition"] == 1
    assert data["operations"]["multiplication"] == 1
    assert data["most_used_operation"] == "addition"


def test_usage_reports_are_isolated(client, auth_headers):
    registration = client.post(
        "/register",
        json={
            "username": "seconduser",
            "email": "second@example.com",
            "password": "SecondPassword123"
        }
    )

    assert registration.status_code == 201

    login = client.post(
        "/login",
        data={
            "username": "seconduser",
            "password": "SecondPassword123"
        }
    )

    assert login.status_code == 200

    token = login.json()["access_token"]
    second_headers = {"Authorization": f"Bearer {token}"}

    add_calculation(
        client, auth_headers, "addition", [10, 5]
    )
    add_calculation(
        client, auth_headers, "addition", [20, 5]
    )
    add_calculation(
        client, second_headers, "multiplication", [8, 5]
    )

    first_report = client.get(
        "/reports/usage",
        headers=auth_headers
    )

    second_report = client.get(
        "/reports/usage",
        headers=second_headers
    )

    assert first_report.status_code == 200
    assert second_report.status_code == 200

    first_data = first_report.json()
    second_data = second_report.json()

    assert first_data["total_calculations"] == 2
    assert first_data["operations"]["addition"] == 2
    assert first_data["operations"]["multiplication"] == 0

    assert second_data["total_calculations"] == 1
    assert second_data["operations"]["addition"] == 0
    assert second_data["operations"]["multiplication"] == 1


def test_report_without_authentication(client):
    response = client.get("/reports/usage")

    assert response.status_code == 401
