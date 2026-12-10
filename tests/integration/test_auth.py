import pytest

from app.models.user import User
from app.auth.security import verify_password
from app.auth.jwt import create_access_token


def test_successful_registration(client):
    response = client.post(
        "/register",
        json={
            "username": "newuser",
            "email": "new@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["username"] == "newuser"
    assert data["email"] == "new@example.com"
    assert "id" in data
    assert "password" not in data
    assert "hashed_password" not in data


def test_password_stored_as_hash(
    client, registered_user, db_session
):
    user = db_session.query(User).filter(
        User.username == registered_user["username"]
    ).first()

    assert user is not None
    assert user.hashed_password != registered_user["password"]
    assert verify_password(
        registered_user["password"],
        user.hashed_password
    )


def test_duplicate_username(client, registered_user):
    response = client.post(
        "/register",
        json={
            "username": registered_user["username"],
            "email": "different@example.com",
            "password": "AnotherPassword123"
        }
    )

    assert response.status_code == 409


def test_duplicate_email(client, registered_user):
    response = client.post(
        "/register",
        json={
            "username": "differentuser",
            "email": registered_user["email"],
            "password": "AnotherPassword123"
        }
    )

    assert response.status_code == 409


@pytest.mark.parametrize(
    "username, email, password",
    [
        ("ab", "test@example.com", "TestPassword123"),
        ("testuser", "invalid-email", "TestPassword123"),
        ("testuser", "test@example.com", "short"),
    ]
)
def test_invalid_registration(
    client, username, email, password
):
    response = client.post(
        "/register",
        json={
            "username": username,
            "email": email,
            "password": password
        }
    )

    assert response.status_code == 422


def test_missing_registration_fields(client):
    response = client.post(
        "/register",
        json={"username": "testuser"}
    )

    assert response.status_code == 422


def test_successful_login(client, registered_user):
    response = client.post(
        "/login",
        data={
            "username": registered_user["username"],
            "password": registered_user["password"]
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["access_token"]
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client, registered_user):
    response = client.post(
        "/login",
        data={
            "username": registered_user["username"],
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == (
        "Incorrect username or password"
    )


def test_login_unknown_user(client):
    response = client.post(
        "/login",
        data={
            "username": "unknownuser",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 401


def test_login_missing_password(client):
    response = client.post(
        "/login",
        data={"username": "testuser"}
    )

    assert response.status_code == 422


def test_profile_without_token(client):
    response = client.get("/users/me")

    assert response.status_code == 401


def test_profile_with_invalid_token(client):
    response = client.get(
        "/users/me",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401


def test_token_for_nonexistent_user(client):
    token = create_access_token(999999, 0)

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 401


def test_profile_with_valid_token(
    client, registered_user, auth_headers
):
    response = client.get(
        "/users/me",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["username"] == registered_user["username"]
    assert data["email"] == registered_user["email"]
    assert "hashed_password" not in data


def test_invalid_token_version(
    client, registered_user, db_session
):
    user = db_session.query(User).filter(
        User.username == registered_user["username"]
    ).first()

    token = create_access_token(
        user.id,
        user.token_version + 1
    )

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 401
