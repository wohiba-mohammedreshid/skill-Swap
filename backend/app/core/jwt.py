"""JWT creation and validation."""

from datetime import datetime, timedelta, timezone
from typing import Any

from jose import JWTError, jwt
from pydantic import BaseModel

from app.config import settings


def _now_utc() -> datetime:
    return datetime.now(timezone.utc)


def create_access_token(sub: str, role: str | None = None) -> str:
    expire = _now_utc() + timedelta(minutes=settings.jwt_access_expire_minutes)
    payload = {
        "sub": sub,
        "type": "access",
        "role": role,
        "exp": expire,
        "iat": _now_utc(),
    }
    return jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )


def create_refresh_token(sub: str) -> str:
    expire = _now_utc() + timedelta(days=settings.jwt_refresh_expire_days)
    payload = {
        "sub": sub,
        "type": "refresh",
        "exp": expire,
        "iat": _now_utc(),
    }
    return jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )


def decode_token(token: str) -> dict[str, Any] | None:
    try:
        return jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
        )
    except JWTError:
        return None
