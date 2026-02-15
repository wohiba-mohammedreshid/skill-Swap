"""Session repository with conflict detection."""

from datetime import datetime
from typing import Optional

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Session, SessionStatus


class SessionRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, session_id: str) -> Optional[Session]:
        result = await self.db.execute(select(Session).where(Session.id == session_id))
        return result.scalar_one_or_none()

    async def create(self, session: Session) -> Session:
        self.db.add(session)
        await self.db.flush()
        await self.db.refresh(session)
        return session

    async def update_status(self, session: Session, status: SessionStatus) -> Session:
        session.status = status
        await self.db.flush()
        await self.db.refresh(session)
        return session

    async def list_for_user(
        self,
        user_id: str,
        as_teacher: bool,
        status: Optional[SessionStatus] = None,
        limit: int = 50,
    ):
        q = select(Session)
        if as_teacher:
            q = q.where(Session.teacher_id == user_id)
        else:
            q = q.where(Session.learner_id == user_id)
        if status:
            q = q.where(Session.status == status)
        q = q.order_by(Session.scheduled_at.desc()).limit(limit)
        result = await self.db.execute(q)
        return list(result.scalars().all())

    async def get_teacher_sessions_in_window(
        self,
        teacher_id: str,
        start: datetime,
        end: datetime,
        exclude_session_id: Optional[str] = None,
    ) -> list[Session]:
        q = select(Session).where(
            and_(
                Session.teacher_id == teacher_id,
                Session.status.in_([SessionStatus.PENDING, SessionStatus.CONFIRMED]),
                Session.scheduled_at >= start,
                Session.scheduled_at < end,
            )
        )
        if exclude_session_id:
            q = q.where(Session.id != exclude_session_id)
        result = await self.db.execute(q)
        return list(result.scalars().all())
