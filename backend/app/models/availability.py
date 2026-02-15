"""User availability slots for scheduling."""

from datetime import time
from typing import TYPE_CHECKING

from datetime import date

from sqlalchemy import String, ForeignKey, Time, Date, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, gen_uuid

if TYPE_CHECKING:
    from .user import User


class AvailabilitySlot(Base, TimestampMixin):
    __tablename__ = "availability_slots"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=gen_uuid
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    day_of_week: Mapped[int] = mapped_column(nullable=False)  # 0=Mon, 6=Sun
    start_time: Mapped[time] = mapped_column(Time, nullable=False)
    end_time: Mapped[time] = mapped_column(Time, nullable=False)
    # Optional: specific date override (null = recurring weekly)
    specific_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    user: Mapped["User"] = relationship("User", back_populates="availability_slots")

    __table_args__ = (
        Index("ix_availability_user_day", "user_id", "day_of_week"),
    )
