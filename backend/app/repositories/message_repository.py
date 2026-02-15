"""Message repository for chat history."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Message


class MessageRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, message: Message) -> Message:
        self.db.add(message)
        await self.db.flush()
        await self.db.refresh(message)
        return message

    async def get_conversation(
        self,
        user_id_1: str,
        user_id_2: str,
        limit: int = 100,
        before_id: str | None = None,
    ):
        q = (
            select(Message)
            .where(
                (
                    ((Message.sender_id == user_id_1) & (Message.receiver_id == user_id_2))
                    | ((Message.sender_id == user_id_2) & (Message.receiver_id == user_id_1))
                )
            )
            .order_by(Message.created_at.desc())
            .limit(limit)
        )
        result = await self.db.execute(q)
        return list(result.scalars().all())
