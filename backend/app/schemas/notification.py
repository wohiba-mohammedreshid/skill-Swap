"""Notification DTOs."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class NotificationResponse(BaseModel):
    id: str
    title: str
    body: Optional[str] = None
    type: str
    read: bool
    payload: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}
