"""Session routes: POST /sessions, GET /sessions, PUT /sessions/:id/status."""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.session_repository import SessionRepository
from app.repositories.user_repository import UserRepository
from app.schemas import SessionCreate, SessionUpdateStatus, SessionResponse
from app.services.session_service import SessionService
from app.middleware.deps import get_current_user_id, get_current_user

router = APIRouter(prefix="/sessions", tags=["sessions"])


def session_service(db: AsyncSession = Depends(get_db)) -> SessionService:
    return SessionService(SessionRepository(db), UserRepository(db))


@router.post("", response_model=SessionResponse)
async def create_session(
    data: SessionCreate,
    service: SessionService = Depends(session_service),
    learner_id: str = Depends(get_current_user_id),
):
    try:
        session = await service.create(learner_id, data)
        return SessionResponse(
            id=session.id,
            teacher_id=session.teacher_id,
            learner_id=session.learner_id,
            skill_id=session.skill_id,
            scheduled_at=session.scheduled_at,
            duration_minutes=session.duration_minutes,
            mode=session.mode,
            location_or_link=session.location_or_link,
            status=session.status.value,
            notes=session.notes,
            created_at=session.created_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=list[SessionResponse])
async def list_sessions(
    as_teacher: bool = Query(False),
    status_filter: str | None = Query(None, alias="status"),
    service: SessionService = Depends(session_service),
    user_id: str = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    from app.models import SessionStatus
    repo = SessionRepository(db)
    status_enum = None
    if status_filter:
        try:
            status_enum = SessionStatus(status_filter.lower())
        except ValueError:
            pass
    sessions = await repo.list_for_user(user_id, as_teacher=as_teacher, status=status_enum)
    return [
        SessionResponse(
            id=s.id,
            teacher_id=s.teacher_id,
            learner_id=s.learner_id,
            skill_id=s.skill_id,
            scheduled_at=s.scheduled_at,
            duration_minutes=s.duration_minutes,
            mode=s.mode,
            location_or_link=s.location_or_link,
            status=s.status.value,
            notes=s.notes,
            created_at=s.created_at,
        )
        for s in sessions
    ]


@router.put("/{session_id}/status", response_model=SessionResponse)
async def update_session_status(
    session_id: str,
    data: SessionUpdateStatus,
    service: SessionService = Depends(session_service),
    user_id: str = Depends(get_current_user_id),
):
    try:
        session = await service.update_status(session_id, user_id, data)
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Session not found"
            )
        return SessionResponse(
            id=session.id,
            teacher_id=session.teacher_id,
            learner_id=session.learner_id,
            skill_id=session.skill_id,
            scheduled_at=session.scheduled_at,
            duration_minutes=session.duration_minutes,
            mode=session.mode,
            location_or_link=session.location_or_link,
            status=session.status.value,
            notes=session.notes,
            created_at=session.created_at,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        )
