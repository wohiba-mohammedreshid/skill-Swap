"""Session scheduling: request, confirm, cancel; availability and conflict checks."""

from datetime import timedelta

from app.models import Session, SessionStatus
from app.repositories.session_repository import SessionRepository
from app.repositories.user_repository import UserRepository
from app.schemas import SessionCreate, SessionUpdateStatus


class SessionService:
    def __init__(
        self,
        session_repo: SessionRepository,
        user_repo: UserRepository,
    ):
        self.session_repo = session_repo
        self.user_repo = user_repo

    def _overlap(self, start1, dur1, start2, dur2) -> bool:
        end1 = start1 + timedelta(minutes=dur1)
        end2 = start2 + timedelta(minutes=dur2)
        return start1 < end2 and start2 < end1

    async def create(
        self,
        learner_id: str,
        data: SessionCreate,
    ) -> Session:
        teacher = await self.user_repo.get_by_id(data.teacher_id)
        if not teacher:
            raise ValueError("Teacher not found")
        if teacher.id == learner_id:
            raise ValueError("Cannot request session with yourself")
        start = data.scheduled_at
        end = start + timedelta(minutes=data.duration_minutes)
        existing = await self.session_repo.get_teacher_sessions_in_window(
            data.teacher_id, start - timedelta(hours=24), end + timedelta(hours=24)
        )
        for ex in existing:
            if self._overlap(
                ex.scheduled_at,
                ex.duration_minutes,
                start,
                data.duration_minutes,
            ):
                raise ValueError("Teacher has a conflicting session at this time")
        session = Session(
            teacher_id=data.teacher_id,
            learner_id=learner_id,
            skill_id=data.skill_id,
            scheduled_at=data.scheduled_at,
            duration_minutes=data.duration_minutes,
            mode=data.mode,
            location_or_link=data.location_or_link,
            notes=data.notes,
            status=SessionStatus.PENDING,
        )
        return await self.session_repo.create(session)

    async def update_status(
        self,
        session_id: str,
        user_id: str,
        data: SessionUpdateStatus,
    ) -> Session | None:
        session = await self.session_repo.get_by_id(session_id)
        if not session:
            return None
        try:
            new_status = SessionStatus(data.status.lower())
        except ValueError:
            raise ValueError("Invalid status")
        if new_status == SessionStatus.CONFIRMED and session.teacher_id != user_id:
            raise ValueError("Only the teacher can confirm")
        if new_status in (SessionStatus.CANCELLED, SessionStatus.NO_SHOW):
            if session.teacher_id != user_id and session.learner_id != user_id:
                raise ValueError("Only teacher or learner can cancel")
        session.status = new_status
        await self.session_repo.update_status(session, new_status)
        return session
