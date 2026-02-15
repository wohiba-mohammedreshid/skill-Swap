"""User model and role enum."""

import enum
from typing import TYPE_CHECKING, Optional

from sqlalchemy import String, Text, Enum, Numeric, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, gen_uuid

if TYPE_CHECKING:
    from .skill import UserSkill
    from .session import Session
    from .message import Message
    from .review import Review
    from .notification import Notification
    from .availability import AvailabilitySlot


class UserRole(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=gen_uuid
    )
    email: Mapped[str] = mapped_column(
        String(255), unique=True, index=True, nullable=False
    )
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    bio: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    location: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    profile_image: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    rating: Mapped[Optional[float]] = mapped_column(
        Numeric(3, 2), nullable=True, default=0
    )  # 0.00 - 5.00
    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole), default=UserRole.USER, nullable=False
    )
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)

    # Relationships
    skills: Mapped[list["UserSkill"]] = relationship(
        "UserSkill", back_populates="user", lazy="selectin"
    )
    sessions_as_learner: Mapped[list["Session"]] = relationship(
        "Session",
        foreign_keys="Session.learner_id",
        back_populates="learner",
        lazy="selectin",
    )
    sessions_as_teacher: Mapped[list["Session"]] = relationship(
        "Session",
        foreign_keys="Session.teacher_id",
        back_populates="teacher",
        lazy="selectin",
    )
    sent_messages: Mapped[list["Message"]] = relationship(
        "Message",
        foreign_keys="Message.sender_id",
        back_populates="sender",
        lazy="selectin",
    )
    reviews_received: Mapped[list["Review"]] = relationship(
        "Review",
        foreign_keys="Review.reviewee_id",
        back_populates="reviewee",
        lazy="selectin",
    )
    reviews_given: Mapped[list["Review"]] = relationship(
        "Review",
        foreign_keys="Review.reviewer_id",
        back_populates="reviewer",
        lazy="selectin",
    )
    notifications: Mapped[list["Notification"]] = relationship(
        "Notification", back_populates="user", lazy="selectin"
    )
    availability_slots: Mapped[list["AvailabilitySlot"]] = relationship(
        "AvailabilitySlot", back_populates="user", lazy="selectin"
    )

    __table_args__ = (
        Index("ix_users_email_lower", "email", postgresql_ops={"email": "LOWER"}),
        Index("ix_users_location", "location"),
        Index("ix_users_rating", "rating"),
    )
