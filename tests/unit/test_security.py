from app.auth.security import hash_password, verify_password


def test_password_hashing():
    password = "TestPassword123"
    hashed = hash_password(password)

    assert hashed != password
    assert hashed.startswith("$argon2")


def test_correct_password():
    password = "TestPassword123"
    hashed = hash_password(password)

    assert verify_password(password, hashed) is True


def test_incorrect_password():
    hashed = hash_password("TestPassword123")

    assert verify_password("WrongPassword123", hashed) is False


def test_password_hashes_are_unique():
    password = "TestPassword123"

    first_hash = hash_password(password)
    second_hash = hash_password(password)

    assert first_hash != second_hash
    assert verify_password(password, first_hash)
    assert verify_password(password, second_hash)


def test_case_sensitive_password():
    hashed = hash_password("TestPassword123")

    assert verify_password("testpassword123", hashed) is False
