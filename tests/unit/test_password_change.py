from unittest.mock import Mock

import pytest
from fastapi import HTTPException

from app.auth.routes import change_password
from app.auth.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import PasswordUpdate


@pytest.fixture
def user():
    return User(
        username="testuser",
        email="test@example.com",
        hashed_password=hash_password("OldPassword123"),
        token_version=0
    )


def test_change_password_success(user):
    db = Mock()

    data = PasswordUpdate(
        current_password="OldPassword123",
        new_password="NewPassword123"
    )

    result = change_password(data, user, db)

    assert result["message"] == "Password updated successfully"
    assert verify_password("NewPassword123", user.hashed_password)
    assert not verify_password("OldPassword123", user.hashed_password)
    assert user.token_version == 1
    db.commit.assert_called_once()


def test_change_password_wrong_current_password(user):
    db = Mock()
    original_hash = user.hashed_password

    data = PasswordUpdate(
        current_password="WrongPassword123",
        new_password="NewPassword123"
    )

    with pytest.raises(HTTPException) as error:
        change_password(data, user, db)

    assert error.value.status_code == 400
    assert error.value.detail == "Current password is incorrect"
    assert user.hashed_password == original_hash
    assert user.token_version == 0
    db.commit.assert_not_called()


def test_change_password_rejects_same_password(user):
    db = Mock()
    original_hash = user.hashed_password

    data = PasswordUpdate(
        current_password="OldPassword123",
        new_password="OldPassword123"
    )

    with pytest.raises(HTTPException) as error:
        change_password(data, user, db)

    assert error.value.status_code == 400
    assert error.value.detail == "New password must be different"
    assert user.hashed_password == original_hash
    assert user.token_version == 0
    db.commit.assert_not_called()


def test_password_change_increments_existing_token_version(user):
    db = Mock()
    user.token_version = 5

    data = PasswordUpdate(
        current_password="OldPassword123",
        new_password="NewPassword123"
    )

    change_password(data, user, db)

    assert user.token_version == 6
    db.commit.assert_called_once()
