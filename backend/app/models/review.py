"""Review and rating after a session. One per (session, reviewer)."""

from typing import TYPE_CHECKING, Optional

from sqlalchemy import String, Text, ForeignKey, Integer, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, gen_uuid

if TYPE_CHECKING:
    from .user import User
    from .session import Session


class Review(Base, TimestampMixin):
    __tablename__ = "reviews"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=gen_uuid
    )
    session_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("sessions.id", ondelete="CASCADE"), nullable=False
    )
    reviewer_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    reviewee_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    rating: Mapped[int] = mapped_column(Integer, nullable=False)  # 1-5
    comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    reviewer: Mapped["User"] = relationship(
        "User", foreign_keys=[reviewer_id], back_populates="reviews_given"
    )
    reviewee: Mapped["User"] = relationship(
        "User", foreign_keys=[reviewee_id], back_populates="reviews_received"
    )

    __table_args__ = (
        UniqueConstraint("session_id", "reviewer_id", name="uq_review_per_session_reviewer"),
        Index("ix_reviews_reviewee", "reviewee_id"),
    )
