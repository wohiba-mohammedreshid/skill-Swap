"""Notification service: create in-app, optionally queue email."""

from app.models import Notification
from app.repositories.notification_repository import NotificationRepository


class NotificationService:
    def __init__(self, notification_repo: NotificationRepository):
        self.notification_repo = notification_repo

    async def create(
        self,
        user_id: str,
        title: str,
        type: str,
        body: str | None = None,
        payload: str | None = None,
    ) -> Notification:
        n = Notification(
            user_id=user_id,
            title=title,
            body=body,
            type=type,
            payload=payload,
        )
        return await self.notification_repo.create(n)

    async def list_for_user(self, user_id: str, unread_only: bool = False, limit: int = 50):
        return await self.notification_repo.list_for_user(
            user_id, unread_only=unread_only, limit=limit
        )

    async def mark_read(self, notification_id: str, user_id: str) -> Notification | None:
        n = await self.notification_repo.get_by_id(notification_id)
        if not n or n.user_id != user_id:
            return None
        return await self.notification_repo.mark_read(n)
