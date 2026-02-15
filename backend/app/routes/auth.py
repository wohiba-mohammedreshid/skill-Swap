"""Auth routes: register, login, refresh."""

from fastapi import APIRouter, Depends, HTTPException
from fastapi import status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.user_repository import UserRepository
from app.schemas import RegisterRequest, LoginRequest, RefreshRequest, Token, UserResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


def auth_service(db: AsyncSession = Depends(get_db)) -> AuthService:
    return AuthService(UserRepository(db))


@router.post("/register", response_model=UserResponse)
async def register(
    data: RegisterRequest,
    service: AuthService = Depends(auth_service),
):
    try:
        user = await service.register(data)
        return UserResponse(
            id=user.id,
            email=user.email,
            name=user.name,
            bio=user.bio,
            location=user.location,
            profile_image=user.profile_image,
            rating=float(user.rating) if user.rating else None,
            created_at=user.created_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/login", response_model=Token)
async def login(
    data: LoginRequest,
    service: AuthService = Depends(auth_service),
):
    try:
        user, token = await service.login(data)
        return token
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))


@router.post("/refresh", response_model=Token)
async def refresh(
    data: RefreshRequest,
    service: AuthService = Depends(auth_service),
):
    try:
        return await service.refresh(data.refresh_token)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
