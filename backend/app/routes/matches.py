"""Matching route: GET /matches?skill=python&location=NYC."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import UserPublic, PaginatedResponse
from app.services.matching_service import MatchingService
from app.config import settings
from app.middleware.deps import get_current_user_id

router = APIRouter(tags=["matches"])


def matching_service(db: AsyncSession = Depends(get_db)) -> MatchingService:
    return MatchingService(db)


@router.get("/matches", response_model=PaginatedResponse[UserPublic])
async def get_matches(
    skill: str = Query(..., min_length=1),
    location: str | None = Query(None),
    min_rating: float | None = Query(None, ge=0, le=5),
    page: int = Query(1, ge=1),
    page_size: int = Query(settings.default_page_size, ge=1, le=settings.max_page_size),
    service: MatchingService = Depends(matching_service),
    _: str = Depends(get_current_user_id),
):
    teachers, total = await service.find_teachers(
        skill=skill,
        location=location,
        min_rating=min_rating,
        page=page,
        page_size=page_size,
    )
    pages = (total + page_size - 1) // page_size if total else 0
    return PaginatedResponse(
        items=[
            UserPublic(
                id=u.id,
                name=u.name,
                bio=u.bio,
                location=u.location,
                profile_image=u.profile_image,
                rating=float(u.rating) if u.rating else None,
            )
            for u, _ in teachers
        ],
        total=total,
        page=page,
        page_size=page_size,
        pages=pages,
    )
