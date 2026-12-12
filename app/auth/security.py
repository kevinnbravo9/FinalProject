from pwdlib import PasswordHash


# Use the recommended password hashing configuration.
password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """Hash a password before storing it in the database."""
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    """Compare a submitted password with its stored hash."""
    return password_hash.verify(password, hashed_password)
