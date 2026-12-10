import pytest
from pydantic import ValidationError

from app.schemas.user import (
    UserCreate,
    UserUpdate,
    PasswordUpdate
)
from app.schemas.calculation import (
    CalculationCreate,
    CalculationUpdate
)


def test_valid_user():
    user = UserCreate(
        username="testuser",
        email="test@example.com",
        password="TestPassword123"
    )

    assert user.username == "testuser"
    assert user.email == "test@example.com"
    assert user.password == "TestPassword123"


@pytest.mark.parametrize(
    "username, email, password",
    [
        ("ab", "test@example.com", "TestPassword123"),
        ("a" * 51, "test@example.com", "TestPassword123"),
        ("testuser", "invalid-email", "TestPassword123"),
        ("testuser", "test@example.com", "short"),
        ("testuser", "test@example.com", "a" * 129),
        ("", "test@example.com", "TestPassword123"),
        ("testuser", "", "TestPassword123"),
        ("testuser", "test@example.com", ""),
    ]
)
def test_invalid_user(username, email, password):
    with pytest.raises(ValidationError):
        UserCreate(
            username=username,
            email=email,
            password=password
        )


def test_valid_profile_update():
    user = UserUpdate(
        username="updateduser",
        email="updated@example.com"
    )

    assert user.username == "updateduser"
    assert user.email == "updated@example.com"


@pytest.mark.parametrize(
    "username, email",
    [
        ("ab", "test@example.com"),
        ("a" * 51, "test@example.com"),
        ("testuser", "invalid-email"),
    ]
)
def test_invalid_profile_update(username, email):
    with pytest.raises(ValidationError):
        UserUpdate(username=username, email=email)


def test_valid_password_update():
    password = PasswordUpdate(
        current_password="OldPassword123",
        new_password="NewPassword123"
    )

    assert password.current_password == "OldPassword123"
    assert password.new_password == "NewPassword123"


@pytest.mark.parametrize("password", ["short", "", "a" * 129])
def test_invalid_password_update(password):
    with pytest.raises(ValidationError):
        PasswordUpdate(
            current_password="OldPassword123",
            new_password=password
        )


@pytest.mark.parametrize(
    "operation",
    [
        "addition",
        "subtraction",
        "multiplication",
        "division",
        "exponentiation",
        "modulus",
    ]
)
def test_valid_calculation(operation):
    calculation = CalculationCreate(
        operation=operation,
        operands=[10, 5]
    )

    assert calculation.operation == operation
    assert calculation.operands == [10.0, 5.0]


@pytest.mark.parametrize(
    "operation, operands",
    [
        ("invalid", [10, 5]),
        ("addition", []),
        ("addition", [10]),
        ("addition", [10, 5, 2]),
        ("addition", ["abc", 5]),
        ("addition", [None, 5]),
        ("addition", [float("inf"), 5]),
        ("addition", [10, float("nan")]),
        ("addition", [float("-inf"), 5]),
    ]
)
def test_invalid_calculation(operation, operands):
    with pytest.raises(ValidationError):
        CalculationCreate(
            operation=operation,
            operands=operands
        )


def test_valid_calculation_update():
    calculation = CalculationUpdate(
        operation="multiplication",
        operands=[8, 5]
    )

    assert calculation.operation == "multiplication"
    assert calculation.operands == [8.0, 5.0]


def test_invalid_calculation_update():
    with pytest.raises(ValidationError):
        CalculationUpdate(
            operation="invalid",
            operands=[8, 5]
        )
