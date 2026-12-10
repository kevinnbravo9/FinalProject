from datetime import datetime, timedelta, timezone

from jose import jwt

from app.auth.jwt import create_access_token, decode_access_token
from app.core.config import settings


def test_create_access_token():
    token = create_access_token(1, 0)

    assert isinstance(token, str)
    assert len(token.split(".")) == 3


def test_decode_valid_token():
    token = create_access_token(5, 0)

    assert decode_access_token(token) == (5, 0)


def test_token_version():
    token = create_access_token(5, 3)

    assert decode_access_token(token) == (5, 3)


def test_token_expiration_claim():
    token = create_access_token(1, 0)

    payload = jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=[settings.ALGORITHM]
    )

    assert payload["exp"] > datetime.now(timezone.utc).timestamp()


def test_expired_token():
    payload = {
        "sub": "1",
        "version": 0,
        "exp": datetime.now(timezone.utc) - timedelta(minutes=5)
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    assert decode_access_token(token) is None


def test_invalid_signature():
    payload = {
        "sub": "1",
        "version": 0,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=5)
    }

    token = jwt.encode(
        payload,
        "incorrect-test-secret-key",
        algorithm=settings.ALGORITHM
    )

    assert decode_access_token(token) is None


def test_malformed_token():
    assert decode_access_token("invalid-token") is None


def test_empty_token():
    assert decode_access_token("") is None


def test_missing_subject():
    payload = {
        "version": 0,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=5)
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    assert decode_access_token(token) is None


def test_missing_token_version():
    payload = {
        "sub": "1",
        "exp": datetime.now(timezone.utc) + timedelta(minutes=5)
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    assert decode_access_token(token) is None


def test_missing_expiration():
    payload = {
        "sub": "1",
        "version": 0
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    assert decode_access_token(token) is None


def test_invalid_user_id():
    token = create_access_token("invalid", 0)

    assert decode_access_token(token) is None


def test_invalid_token_version():
    token = create_access_token(1, "invalid")

    assert decode_access_token(token) is None
