"""User profile service."""

from app.models import User
from app.repositories.user_repository import UserRepository
from app.schemas import UserUpdate, UserResponse, UserPublic


class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def get_by_id(self, user_id: str, include_email: bool = False) -> User | None:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            return None
        return user

    async def update(self, user_id: str, data: UserUpdate) -> User | None:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            return None
        if data.name is not None:
            user.name = data.name
        if data.bio is not None:
            user.bio = data.bio
        if data.location is not None:
            user.location = data.location
        if data.profile_image is not None:
            user.profile_image = data.profile_image
        await self.user_repo.update(user)
        return user
