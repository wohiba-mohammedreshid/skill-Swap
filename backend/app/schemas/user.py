"""User DTOs."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    name: str = Field(..., min_length=1, max_length=255)


class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    bio: Optional[str] = None
    location: Optional[str] = Field(None, max_length=255)
    profile_image: Optional[str] = Field(None, max_length=512)


class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    bio: Optional[str] = None
    location: Optional[str] = None
    profile_image: Optional[str] = None
    rating: Optional[float] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class UserPublic(BaseModel):
    """Public profile (no email)."""

    id: str
    name: str
    bio: Optional[str] = None
    location: Optional[str] = None
    profile_image: Optional[str] = None
    rating: Optional[float] = None

    model_config = {"from_attributes": True}
