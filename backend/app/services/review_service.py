"""Review service: create review, update average rating, prevent duplicates."""

from decimal import Decimal

from app.models import Review, Session, SessionStatus
from app.repositories.review_repository import ReviewRepository
from app.repositories.session_repository import SessionRepository
from app.repositories.user_repository import UserRepository
from app.schemas import ReviewCreate


class ReviewService:
    def __init__(
        self,
        review_repo: ReviewRepository,
        session_repo: SessionRepository,
        user_repo: UserRepository,
    ):
        self.review_repo = review_repo
        self.session_repo = session_repo
        self.user_repo = user_repo

    async def create(self, reviewer_id: str, data: ReviewCreate) -> Review:
        session = await self.session_repo.get_by_id(data.session_id)
        if not session:
            raise ValueError("Session not found")
        if session.status != SessionStatus.COMPLETED:
            raise ValueError("Can only review completed sessions")
        if session.learner_id != reviewer_id and session.teacher_id != reviewer_id:
            raise ValueError("You did not participate in this session")
        if data.reviewee_id != session.teacher_id and data.reviewee_id != session.learner_id:
            raise ValueError("Reviewee must be the other participant")
        if session.teacher_id == reviewer_id and data.reviewee_id != session.learner_id:
            raise ValueError("Reviewee must be the learner")
        if session.learner_id == reviewer_id and data.reviewee_id != session.teacher_id:
            raise ValueError("Reviewee must be the teacher")
        exists = await self.review_repo.exists_for_session_reviewer(
            data.session_id, reviewer_id
        )
        if exists:
            raise ValueError("You already reviewed this session")
        review = Review(
            session_id=data.session_id,
            reviewer_id=reviewer_id,
            reviewee_id=data.reviewee_id,
            rating=data.rating,
            comment=data.comment,
        )
        review = await self.review_repo.create(review)
        await self._update_reviewee_rating(data.reviewee_id)
        return review

    async def _update_reviewee_rating(self, user_id: str) -> None:
        avg = await self.review_repo.average_rating(user_id)
        if avg is not None:
            user = await self.user_repo.get_by_id(user_id)
            if user:
                user.rating = Decimal(str(round(avg, 2)))
                await self.user_repo.update(user)
