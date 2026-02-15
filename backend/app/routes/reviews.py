"""Review routes: POST /reviews, GET /users/:id/reviews."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.review_repository import ReviewRepository
from app.repositories.session_repository import SessionRepository
from app.repositories.user_repository import UserRepository
from app.schemas import ReviewCreate, ReviewResponse
from app.services.review_service import ReviewService
from app.middleware.deps import get_current_user_id

router = APIRouter(tags=["reviews"])


def review_service(db: AsyncSession = Depends(get_db)) -> ReviewService:
    return ReviewService(
        ReviewRepository(db),
        SessionRepository(db),
        UserRepository(db),
    )


@router.post("/reviews", response_model=ReviewResponse)
async def create_review(
    data: ReviewCreate,
    service: ReviewService = Depends(review_service),
    reviewer_id: str = Depends(get_current_user_id),
):
    try:
        review = await service.create(reviewer_id, data)
        return ReviewResponse(
            id=review.id,
            session_id=review.session_id,
            reviewer_id=review.reviewer_id,
            reviewee_id=review.reviewee_id,
            rating=review.rating,
            comment=review.comment,
            created_at=review.created_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/users/{user_id}/reviews", response_model=list[ReviewResponse])
async def list_user_reviews(
    user_id: str,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(get_current_user_id),
):
    repo = ReviewRepository(db)
    reviews = await repo.list_by_reviewee(user_id)
    return [
        ReviewResponse(
            id=r.id,
            session_id=r.session_id,
            reviewer_id=r.reviewer_id,
            reviewee_id=r.reviewee_id,
            rating=r.rating,
            comment=r.comment,
            created_at=r.created_at,
        )
        for r in reviews
    ]
