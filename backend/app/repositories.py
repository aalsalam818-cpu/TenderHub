"""Small repository layer for the staged SQLAlchemy migration.

Repositories accept a caller-owned Session. They never commit or close it;
transaction boundaries remain the responsibility of session_scope or the
calling service. This keeps route migration explicit and testable.
"""
from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import AuditLog, Source, TenderReviewQueue, User


class UserRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_email(self, email: str) -> User | None:
        return self.session.scalar(select(User).where(func.lower(User.email) == email.strip().lower()))

    def get_by_id(self, user_id: int) -> User | None:
        return self.session.get(User, user_id)

    def add(self, user: User) -> User:
        self.session.add(user)
        self.session.flush()
        return user

    def counts(self) -> tuple[int, int]:
        total = self.session.scalar(select(func.count()).select_from(User)) or 0
        active_staff = self.session.scalar(
            select(func.count()).select_from(User).where(User.role != "owner", User.active.is_(True))
        ) or 0
        return int(total), int(active_staff)


class AuditLogRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, entry: AuditLog) -> AuditLog:
        self.session.add(entry)
        self.session.flush()
        return entry

    def list_with_actor(self, limit: int = 100) -> list[dict[str, object]]:
        if limit < 1 or limit > 500:
            raise ValueError("limit must be between 1 and 500")
        statement = (
            select(AuditLog, User.email)
            .outerjoin(User, User.id == AuditLog.actor_id)
            .order_by(AuditLog.id.desc())
            .limit(limit)
        )
        return [
            {
                "id": entry.id,
                "actor_email": email,
                "action": entry.action,
                "target": entry.target,
                "outcome": entry.outcome,
                "created_at": entry.created_at,
            }
            for entry, email in self.session.execute(statement).all()
        ]


class SourceRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def list_enabled(self) -> list[Source]:
        statement = select(Source).where(Source.enabled.is_(True)).order_by(Source.name)
        return list(self.session.scalars(statement).all())

    def get_by_id(self, source_id: int) -> Source | None:
        return self.session.get(Source, source_id)

    def list_all(self) -> list[Source]:
        statement = select(Source).order_by(Source.id.desc())
        return list(self.session.scalars(statement).all())

    def add(self, source: Source) -> Source:
        self.session.add(source)
        self.session.flush()
        return source

    def update_fields(self, source_id: int, changes: dict[str, object]) -> Source | None:
        allowed = {"name", "country", "url", "enabled", "reliability", "updated_at"}
        if not changes or not set(changes).issubset(allowed):
            raise ValueError("changes contain no fields or unsupported source fields")
        source = self.session.get(Source, source_id)
        if source is None:
            return None
        for field, value in changes.items():
            setattr(source, field, value)
        self.session.flush()
        return source


class TenderReviewRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, tender: TenderReviewQueue) -> TenderReviewQueue:
        self.session.add(tender)
        self.session.flush()
        return tender

    def list_all(self, review_status: str | None = None) -> list[TenderReviewQueue]:
        statement = select(TenderReviewQueue).order_by(TenderReviewQueue.id.desc())
        if review_status is not None:
            statement = statement.where(TenderReviewQueue.review_status == review_status)
        return list(self.session.scalars(statement).all())

    def review_pending(self, tender_id: int, review_status: str, reviewer_note: str, updated_at: str) -> TenderReviewQueue | None:
        tender = self.session.get(TenderReviewQueue, tender_id)
        if tender is None or tender.review_status != "pending":
            return None
        tender.review_status = review_status
        tender.reviewer_note = reviewer_note
        tender.updated_at = updated_at
        self.session.flush()
        return tender

    def list_pending(self, limit: int = 100) -> list[TenderReviewQueue]:
        if limit < 1 or limit > 500:
            raise ValueError("limit must be between 1 and 500")
        statement = (
            select(TenderReviewQueue)
            .where(TenderReviewQueue.review_status == "pending")
            .order_by(TenderReviewQueue.created_at, TenderReviewQueue.id)
            .limit(limit)
        )
        return list(self.session.scalars(statement).all())
