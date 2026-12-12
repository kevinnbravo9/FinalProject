from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from app.core.config import settings


def create_access_token(user_id: int, token_version: int) -> str:
    """Create a signed access token with an expiration time."""
    expiration = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    # Include the token version so old tokens can be invalidated.
    payload = {
        "sub": str(user_id),
        "version": token_version,
        "exp": expiration
    }

    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )


def decode_access_token(token: str):
    """Validate a token and return the user ID and token version."""
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.ALGORITHM],
            options={"require_exp": True}
        )

        user_id = payload.get("sub")
        version = payload.get("version")

        if user_id is None or version is None:
            return None

        return int(user_id), int(version)

    # Reject invalid, expired, or incorrectly formatted tokens.
    except (JWTError, ValueError, TypeError):
        return None
