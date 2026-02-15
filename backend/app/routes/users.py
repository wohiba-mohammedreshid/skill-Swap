"""User profile routes: GET /users/:id, PUT /users/:id."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.user_repository import UserRepository
from app.schemas import UserResponse, UserPublic, UserUpdate
from app.services.user_service import UserService
from app.middleware.deps import get_current_user, get_current_user_id
from app.models import UserRole

router = APIRouter(prefix="/users", tags=["users"])


def user_service(db: AsyncSession = Depends(get_db)) -> UserService:
    return UserService(UserRepository(db))


@router.get("/{user_id}", response_model=UserPublic)
async def get_user(
    user_id: str,
    service: UserService = Depends(user_service),
    _: str = Depends(get_current_user_id),
):
    user = await service.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return UserPublic(
        id=user.id,
        name=user.name,
        bio=user.bio,
        location=user.location,
        profile_image=user.profile_image,
        rating=float(user.rating) if user.rating else None,
    )


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: str,
    data: UserUpdate,
    service: UserService = Depends(user_service),
    current_user = Depends(get_current_user),
):
    if current_user.id != user_id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Can only edit own profile")
    user = await service.update(user_id, data)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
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
