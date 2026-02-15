"""Review repository."""

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Review


class ReviewRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, review_id: str):
        result = await self.db.execute(select(Review).where(Review.id == review_id))
        return result.scalar_one_or_none()

    async def create(self, review: Review) -> Review:
        self.db.add(review)
        await self.db.flush()
        await self.db.refresh(review)
        return review

    async def exists_for_session_reviewer(self, session_id: str, reviewer_id: str) -> bool:
        result = await self.db.execute(
            select(Review.id).where(
                Review.session_id == session_id,
                Review.reviewer_id == reviewer_id,
            )
        )
        return result.scalar_one_or_none() is not None

    async def list_by_reviewee(self, reviewee_id: str, limit: int = 50):
        result = await self.db.execute(
            select(Review)
            .where(Review.reviewee_id == reviewee_id)
            .order_by(Review.created_at.desc())
            .limit(limit)
        )
        return list(result.scalars().all())

    async def average_rating(self, user_id: str) -> float | None:
        result = await self.db.execute(
            select(func.avg(Review.rating)).where(Review.reviewee_id == user_id)
        )
        val = result.scalar()
        return float(val) if val is not None else None
