"""Session (scheduled learning session) model."""

import enum
from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import String, Text, ForeignKey, DateTime, Enum, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, gen_uuid

if TYPE_CHECKING:
    from .user import User


class SessionStatus(str, enum.Enum):
    PENDING = "pending"    # requested, awaiting confirm
    CONFIRMED = "confirmed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    NO_SHOW = "no_show"


class Session(Base, TimestampMixin):
    __tablename__ = "sessions"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=gen_uuid
    )
    teacher_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    learner_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    skill_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("skills.id", ondelete="CASCADE"), nullable=False
    )
    scheduled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    duration_minutes: Mapped[int] = mapped_column(nullable=False, default=60)
    mode: Mapped[str] = mapped_column(String(32), nullable=False)  # virtual, in_person
    location_or_link: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[SessionStatus] = mapped_column(
        Enum(SessionStatus), default=SessionStatus.PENDING, nullable=False
    )
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    teacher: Mapped["User"] = relationship(
        "User", foreign_keys=[teacher_id], back_populates="sessions_as_teacher"
    )
    learner: Mapped["User"] = relationship(
        "User", foreign_keys=[learner_id], back_populates="sessions_as_learner"
    )

    __table_args__ = (
        Index("ix_sessions_teacher_scheduled", "teacher_id", "scheduled_at"),
        Index("ix_sessions_learner_scheduled", "learner_id", "scheduled_at"),
        Index("ix_sessions_status", "status"),
    )
