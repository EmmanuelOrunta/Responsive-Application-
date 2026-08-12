from __future__ import annotations

import hashlib
import hmac
import secrets

from sqlalchemy import select

from services.database_service import User

PBKDF2_ITERATIONS = 200_000


def _hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    derived_key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        PBKDF2_ITERATIONS,
    ).hex()
    return f"{salt}${derived_key}"


def _verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, known_hash = stored_hash.split("$", maxsplit=1)
    except ValueError:
        return False

    candidate_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        PBKDF2_ITERATIONS,
    ).hex()
    return hmac.compare_digest(candidate_hash, known_hash)


def register_user(session, name: str, email: str, password: str) -> tuple[bool, str]:
    clean_name = name.strip()
    clean_email = email.strip().lower()

    if not clean_name:
        return False, "Name is required."
    if not clean_email:
        return False, "Email is required."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    existing_user = session.scalar(select(User).where(User.email == clean_email))
    if existing_user:
        return False, "An account with this email already exists."

    user = User(
        name=clean_name,
        email=clean_email,
        password_hash=_hash_password(password),
    )
    session.add(user)
    session.commit()
    return True, "Registration successful. You can now log in."


def authenticate_user(session, email: str, password: str) -> User | None:
    clean_email = email.strip().lower()
    user = session.scalar(select(User).where(User.email == clean_email))
    if not user:
        return None

    if not _verify_password(password, user.password_hash):
        return None
    return user


def get_user_by_id(session, user_id: int) -> User | None:
    return session.get(User, user_id)
