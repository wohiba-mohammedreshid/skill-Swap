"""Skill and UserSkill service."""

from app.models import Skill, UserSkill, SkillType
from app.repositories.skill_repository import SkillRepository
from app.schemas import SkillCreate, UserSkillCreate


class SkillService:
    def __init__(self, skill_repo: SkillRepository):
        self.skill_repo = skill_repo

    async def create_skill(self, data: SkillCreate) -> Skill:
        existing = await self.skill_repo.get_skill_by_name(data.name)
        if existing:
            return existing
        skill = Skill(name=data.name.strip(), description=data.description)
        return await self.skill_repo.create_skill(skill)

    async def get_or_create_skill_by_name(self, name: str) -> Skill:
        s = await self.skill_repo.get_skill_by_name(name)
        if s:
            return s
        skill = Skill(name=name.strip())
        return await self.skill_repo.create_skill(skill)

    async def list_skills(self, search: str | None = None):
        return await self.skill_repo.list_skills(search=search)

    async def add_user_skill(self, user_id: str, data: UserSkillCreate) -> UserSkill:
        skill = await self.skill_repo.get_skill_by_id(data.skill_id)
        if not skill:
            raise ValueError("Skill not found")
        try:
            skill_type = SkillType(data.skill_type.lower())
        except ValueError:
            raise ValueError("skill_type must be 'teach' or 'learn'")
        user_skill = UserSkill(
            user_id=user_id,
            skill_id=data.skill_id,
            skill_type=skill_type,
            proficiency=data.proficiency,
        )
        return await self.skill_repo.create_user_skill(user_skill)
