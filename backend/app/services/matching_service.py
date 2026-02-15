"""
Matching engine: find teachers for a skill with filters and ranking.
Strategy: filter by skill + optional location/availability, sort by rating, paginate.
"""

from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import User, UserSkill, Skill, SkillType


class MatchingService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def find_teachers(
        self,
        skill: str,
        location: str | None = None,
        min_rating: float | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[list[tuple[User, float]], int]:
        """
        Returns (list of (user, rating), total_count).
        Ranking: sort by teacher rating DESC, then by number of completed sessions (future).
        """
        # Subquery: user_id of people who TEACH this skill (by name match)
        skill_match = (
            select(UserSkill.user_id)
            .join(Skill, UserSkill.skill_id == Skill.id)
            .where(
                and_(
                    UserSkill.skill_type == SkillType.TEACH,
                    Skill.name.ilike(f"%{skill}%"),
                )
            )
        )
        q = (
            select(User, func.coalesce(User.rating, 0).label("sort_rating"))
            .where(
                User.id.in_(skill_match),
                User.is_active == True,
            )
        )
        if location:
            q = q.where(User.location.ilike(f"%{location}%"))
        if min_rating is not None:
            q = q.where(User.rating >= min_rating)

        # Count total with same filters
        count_q = select(func.count()).select_from(User).where(
            User.id.in_(skill_match),
            User.is_active == True,
        )
        if location:
            count_q = count_q.where(User.location.ilike(f"%{location}%"))
        if min_rating is not None:
            count_q = count_q.where(User.rating >= min_rating)
        total_result = await self.db.execute(count_q)
        total = total_result.scalar() or 0

        # Order by rating DESC (prioritize higher-rated teachers)
        q = q.order_by(func.coalesce(User.rating, 0).desc())
        q = q.offset((page - 1) * page_size).limit(page_size)
        result = await self.db.execute(q)
        rows = result.all()
        return [(row[0], float(row[1])) for row in rows], total
