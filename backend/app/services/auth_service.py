"""Authentication service: register, login, refresh."""

from app.core.security import verify_password, get_password_hash
from app.core.jwt import create_access_token, create_refresh_token, decode_token
from app.config import settings
from app.models import User, UserRole
from app.repositories.user_repository import UserRepository
from app.schemas import LoginRequest, RegisterRequest, Token


class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def register(self, data: RegisterRequest) -> User:
        existing = await self.user_repo.get_by_email(data.email)
        if existing:
            raise ValueError("Email already registered")
        user = User(
            email=data.email.lower().strip(),
            password_hash=get_password_hash(data.password),
            name=data.name.strip(),
            role=UserRole.USER,
        )
        return await self.user_repo.create(user)

    async def login(self, data: LoginRequest) -> tuple[User, Token]:
        user = await self.user_repo.get_by_email(data.email)
        if not user or not verify_password(data.password, user.password_hash):
            raise ValueError("Invalid email or password")
        if not user.is_active:
            raise ValueError("Account is disabled")
        access = create_access_token(str(user.id), user.role.value)
        refresh = create_refresh_token(str(user.id))
        expires_in = settings.jwt_access_expire_minutes * 60
        token = Token(
            access_token=access,
            refresh_token=refresh,
            expires_in=expires_in,
        )
        return user, token

    async def refresh(self, refresh_token: str) -> Token:
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise ValueError("Invalid refresh token")
        user_id = payload.get("sub")
        if not user_id:
            raise ValueError("Invalid refresh token")
        user = await self.user_repo.get_by_id(user_id)
        if not user or not user.is_active:
            raise ValueError("User not found or inactive")
        access = create_access_token(str(user.id), user.role.value)
        new_refresh = create_refresh_token(str(user.id))
        return Token(
            access_token=access,
            refresh_token=new_refresh,
            expires_in=settings.jwt_access_expire_minutes * 60,
        )
