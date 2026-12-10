import pytest

from app.models.user import User
from app.auth.security import verify_password


def test_update_profile(client, auth_headers):
    response = client.put(
        "/users/me",
        headers=auth_headers,
        json={
            "username": "updateduser",
            "email": "updated@example.com"
        }
    )

    assert response.status_code == 200
    assert response.json()["username"] == "updateduser"
    assert response.json()["email"] == "updated@example.com"

    profile = client.get("/users/me", headers=auth_headers)

    assert profile.status_code == 200
    assert profile.json()["username"] == "updateduser"
    assert profile.json()["email"] == "updated@example.com"


def test_profile_update_persistence(
    client, auth_headers, db_session
):
    response = client.put(
        "/users/me",
        headers=auth_headers,
        json={
            "username": "updateduser",
            "email": "updated@example.com"
        }
    )

    assert response.status_code == 200

    db_session.expire_all()

    user = db_session.query(User).filter(
        User.username == "updateduser"
    ).first()

    assert user is not None
    assert user.email == "updated@example.com"


def test_login_after_username_update(
    client, auth_headers, registered_user
):
    response = client.put(
        "/users/me",
        headers=auth_headers,
        json={
            "username": "updateduser",
            "email": registered_user["email"]
        }
    )

    assert response.status_code == 200

    old_login = client.post(
        "/login",
        data={
            "username": registered_user["username"],
            "password": registered_user["password"]
        }
    )

    assert old_login.status_code == 401

    new_login = client.post(
        "/login",
        data={
            "username": "updateduser",
            "password": registered_user["password"]
        }
    )

    assert new_login.status_code == 200


@pytest.mark.parametrize(
    "username, email",
    [
        ("seconduser", "updated@example.com"),
        ("updateduser", "second@example.com"),
    ]
)
def test_duplicate_profile_update(
    client, auth_headers, registered_user, username, email
):
    second_user = client.post(
        "/register",
        json={
            "username": "seconduser",
            "email": "second@example.com",
            "password": "SecondPassword123"
        }
    )

    assert second_user.status_code == 201

    response = client.put(
        "/users/me",
        headers=auth_headers,
        json={
            "username": username,
            "email": email
        }
    )

    assert response.status_code == 409

    profile = client.get("/users/me", headers=auth_headers)

    assert profile.status_code == 200
    assert profile.json()["username"] == registered_user["username"]
    assert profile.json()["email"] == registered_user["email"]


@pytest.mark.parametrize(
    "username, email",
    [
        ("ab", "updated@example.com"),
        ("updateduser", "invalid-email"),
        ("", "updated@example.com"),
    ]
)
def test_invalid_profile_update(
    client, auth_headers, username, email
):
    response = client.put(
        "/users/me",
        headers=auth_headers,
        json={
            "username": username,
            "email": email
        }
    )

    assert response.status_code == 422


def test_unauthorized_profile_update(client):
    response = client.put(
        "/users/me",
        json={
            "username": "updateduser",
            "email": "updated@example.com"
        }
    )

    assert response.status_code == 401


def test_successful_password_change(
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
    assert response.json()["message"] == (
        "Password updated successfully"
    )

    old_login = client.post(
        "/login",
        data={
            "username": registered_user["username"],
            "password": registered_user["password"]
        }
    )

    assert old_login.status_code == 401

    new_login = client.post(
        "/login",
        data={
            "username": registered_user["username"],
            "password": "NewPassword123"
        }
    )

    assert new_login.status_code == 200


def test_wrong_current_password(
    client, auth_headers, registered_user
):
    response = client.put(
        "/users/me/password",
        headers=auth_headers,
        json={
            "current_password": "WrongPassword123",
            "new_password": "NewPassword123"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Current password is incorrect"
    )

    login = client.post(
        "/login",
        data={
            "username": registered_user["username"],
            "password": registered_user["password"]
        }
    )

    assert login.status_code == 200


def test_same_password_rejected(
    client, auth_headers, registered_user
):
    response = client.put(
        "/users/me/password",
        headers=auth_headers,
        json={
            "current_password": registered_user["password"],
            "new_password": registered_user["password"]
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "New password must be different"
    )


@pytest.mark.parametrize("password", ["short", "", "a" * 129])
def test_invalid_new_password(
    client, auth_headers, registered_user, password
):
    response = client.put(
        "/users/me/password",
        headers=auth_headers,
        json={
            "current_password": registered_user["password"],
            "new_password": password
        }
    )

    assert response.status_code == 422


def test_unauthorized_password_change(client):
    response = client.put(
        "/users/me/password",
        json={
            "current_password": "OldPassword123",
            "new_password": "NewPassword123"
        }
    )

    assert response.status_code == 401


def test_password_change_invalidates_old_token(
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

    old_profile = client.get(
        "/users/me",
        headers=auth_headers
    )

    assert old_profile.status_code == 401

    login = client.post(
        "/login",
        data={
            "username": registered_user["username"],
            "password": "NewPassword123"
        }
    )

    assert login.status_code == 200

    new_token = login.json()["access_token"]

    new_profile = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {new_token}"}
    )

    assert new_profile.status_code == 200


def test_updated_password_stored_securely(
    client, auth_headers, registered_user, db_session
):
    user = db_session.query(User).filter(
        User.username == registered_user["username"]
    ).first()

    old_hash = user.hashed_password
    old_version = user.token_version

    response = client.put(
        "/users/me/password",
        headers=auth_headers,
        json={
            "current_password": registered_user["password"],
            "new_password": "NewPassword123"
        }
    )

    assert response.status_code == 200

    db_session.refresh(user)

    assert user.hashed_password != old_hash
    assert user.hashed_password != "NewPassword123"
    assert verify_password("NewPassword123", user.hashed_password)
    assert not verify_password(
        registered_user["password"],
        user.hashed_password
    )
    assert user.token_version == old_version + 1
