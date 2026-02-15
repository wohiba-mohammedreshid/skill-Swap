"""Skill and UserSkill (teach/learn) models."""

import enum
from typing import TYPE_CHECKING, Optional

from sqlalchemy import String, Text, Enum, ForeignKey, Index, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin, gen_uuid

if TYPE_CHECKING:
    from .user import User


class SkillType(str, enum.Enum):
    TEACH = "teach"
    LEARN = "learn"


class Skill(Base, TimestampMixin):
    __tablename__ = "skills"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=gen_uuid
    )
    name: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    user_skills: Mapped[list["UserSkill"]] = relationship(
        "UserSkill", back_populates="skill", lazy="selectin"
    )

    __table_args__ = (
        Index("ix_skills_name_lower", "name", postgresql_ops={"name": "LOWER"}),
    )


class UserSkill(Base, TimestampMixin):
    """Links user to a skill as teacher or learner. Proficiency for teach."""

    __tablename__ = "user_skills"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=gen_uuid
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    skill_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("skills.id", ondelete="CASCADE"), nullable=False
    )
    skill_type: Mapped[SkillType] = mapped_column(
        Enum(SkillType), nullable=False
    )
    proficiency: Mapped[Optional[str]] = mapped_column(
        String(64), nullable=True
    )  # Beginner, Intermediate, Expert (for teach)

    user: Mapped["User"] = relationship("User", back_populates="skills")
    skill: Mapped["Skill"] = relationship("Skill", back_populates="user_skills")

    __table_args__ = (
        UniqueConstraint("user_id", "skill_id", "skill_type", name="uq_user_skill_type"),
        Index("ix_user_skills_user_skill_type", "user_id", "skill_id", "skill_type"),
        Index("ix_user_skills_skill_type", "skill_id", "skill_type"),
    )
