"""Skill and UserSkill repository."""

from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Skill, UserSkill


class SkillRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_skill_by_id(self, skill_id: str) -> Optional[Skill]:
        result = await self.db.execute(select(Skill).where(Skill.id == skill_id))
        return result.scalar_one_or_none()

    async def get_skill_by_name(self, name: str) -> Optional[Skill]:
        result = await self.db.execute(
            select(Skill).where(Skill.name.ilike(name.strip()))
        )
        return result.scalar_one_or_none()

    async def list_skills(self, search: Optional[str] = None, limit: int = 100):
        q = select(Skill)
        if search:
            q = q.where(Skill.name.ilike(f"%{search}%"))
        q = q.order_by(Skill.name).limit(limit)
        result = await self.db.execute(q)
        return list(result.scalars().all())

    async def create_skill(self, skill: Skill) -> Skill:
        self.db.add(skill)
        await self.db.flush()
        await self.db.refresh(skill)
        return skill

    async def create_user_skill(self, user_skill: UserSkill) -> UserSkill:
        self.db.add(user_skill)
        await self.db.flush()
        await self.db.refresh(user_skill)
        return user_skill

    async def get_user_skills(self, user_id: str):
        result = await self.db.execute(
            select(UserSkill, Skill)
            .join(Skill, UserSkill.skill_id == Skill.id)
            .where(UserSkill.user_id == user_id)
        )
        return result.all()
