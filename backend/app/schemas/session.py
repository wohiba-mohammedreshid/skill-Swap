"""Session DTOs."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class SessionCreate(BaseModel):
    teacher_id: str
    skill_id: str
    scheduled_at: datetime
    duration_minutes: int = Field(60, ge=15, le=240)
    mode: str = Field(..., pattern="^(virtual|in_person)$")
    location_or_link: Optional[str] = None
    notes: Optional[str] = None


class SessionUpdateStatus(BaseModel):
    status: str  # confirmed | completed | cancelled | no_show


class SessionResponse(BaseModel):
    id: str
    teacher_id: str
    learner_id: str
    skill_id: str
    scheduled_at: datetime
    duration_minutes: int
    mode: str
    location_or_link: Optional[str] = None
    status: str
    notes: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}
