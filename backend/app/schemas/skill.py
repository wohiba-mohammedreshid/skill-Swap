"""Skill DTOs."""

from typing import Optional

from pydantic import BaseModel, Field


class SkillCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=128)
    description: Optional[str] = None


class SkillResponse(BaseModel):
    id: str
    name: str
    description: Optional[str] = None

    model_config = {"from_attributes": True}


class UserSkillCreate(BaseModel):
    skill_id: str
    skill_type: str  # teach | learn
    proficiency: Optional[str] = Field(None, max_length=64)


class UserSkillResponse(BaseModel):
    id: str
    skill_id: str
    skill_type: str
    proficiency: Optional[str] = None
    skill_name: Optional[str] = None

    model_config = {"from_attributes": True}
