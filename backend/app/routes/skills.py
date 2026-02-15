"""Skill routes: POST /skills, GET /skills, POST /users/:id/skills."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.skill_repository import SkillRepository
from app.schemas import SkillCreate, SkillResponse, UserSkillCreate, UserSkillResponse
from app.services.skill_service import SkillService
from app.middleware.deps import get_current_user_id

router = APIRouter(tags=["skills"])


def skill_service(db: AsyncSession = Depends(get_db)) -> SkillService:
    return SkillService(SkillRepository(db))


@router.post("/skills", response_model=SkillResponse)
async def create_skill(
    data: SkillCreate,
    service: SkillService = Depends(skill_service),
    _: str = Depends(get_current_user_id),
):
    skill = await service.create_skill(data)
    return SkillResponse(id=skill.id, name=skill.name, description=skill.description)


@router.get("/skills", response_model=list[SkillResponse])
async def list_skills(
    search: str | None = None,
    service: SkillService = Depends(skill_service),
):
    skills = await service.list_skills(search=search)
    return [SkillResponse(id=s.id, name=s.name, description=s.description) for s in skills]


@router.post("/users/{user_id}/skills", response_model=UserSkillResponse)
async def add_user_skill(
    user_id: str,
    data: UserSkillCreate,
    service: SkillService = Depends(skill_service),
    current_user_id: str = Depends(get_current_user_id),
):
    if current_user_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Can only add skills to own profile")
    try:
        user_skill = await service.add_user_skill(user_id, data)
        return UserSkillResponse(
            id=user_skill.id,
            skill_id=user_skill.skill_id,
            skill_type=user_skill.skill_type.value,
            proficiency=user_skill.proficiency,
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
