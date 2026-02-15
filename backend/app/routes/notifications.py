"""Notification routes: GET /notifications, PUT /notifications/:id/read."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.notification_repository import NotificationRepository
from app.schemas import NotificationResponse
from app.services.notification_service import NotificationService
from app.middleware.deps import get_current_user_id

router = APIRouter(prefix="/notifications", tags=["notifications"])


def notification_service(db: AsyncSession = Depends(get_db)) -> NotificationService:
    return NotificationService(NotificationRepository(db))


@router.get("", response_model=list[NotificationResponse])
async def list_notifications(
    unread_only: bool = False,
    service: NotificationService = Depends(notification_service),
    user_id: str = Depends(get_current_user_id),
):
    notifications = await service.list_for_user(user_id, unread_only=unread_only)
    return [
        NotificationResponse(
            id=n.id,
            title=n.title,
            body=n.body,
            type=n.type,
            read=n.read,
            payload=n.payload,
            created_at=n.created_at,
        )
        for n in notifications
    ]


@router.put("/{notification_id}/read", response_model=NotificationResponse)
async def mark_notification_read(
    notification_id: str,
    service: NotificationService = Depends(notification_service),
    user_id: str = Depends(get_current_user_id),
):
    n = await service.mark_read(notification_id, user_id)
    if not n:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notification not found")
    return NotificationResponse(
        id=n.id,
        title=n.title,
        body=n.body,
        type=n.type,
        read=n.read,
        payload=n.payload,
        created_at=n.created_at,
    )
