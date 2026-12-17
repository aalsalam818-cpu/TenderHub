import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.db_config import create_database_engine
from app.db_session import create_session_factory, session_scope
from app.models import AuditLog, Base, Source, TenderReviewQueue, User
from app.repositories import (
    AuditLogRepository,
    SourceRepository,
    TenderReviewRepository,
    UserRepository,
)


def make_factory(tmp_path):
    engine = create_database_engine(
        f"sqlite:///{(tmp_path / 'sessions.sqlite3').as_posix()}"
    )
    Base.metadata.create_all(engine)
    return engine, create_session_factory(engine)


def test_session_scope_commits_and_repository_reads_user(tmp_path):
    engine, factory = make_factory(tmp_path)
    with session_scope(factory) as session:
        user = User(
            email="owner@example.test",
            password_hash="hash",
            role="owner",
            created_at="now",
        )
        UserRepository(session).add(user)

    with Session(engine) as session:
        found = UserRepository(session).get_by_email("owner@example.test")
        assert found is not None
        assert found.role == "owner"
    engine.dispose()


def test_session_scope_rolls_back_on_error(tmp_path):
    engine, factory = make_factory(tmp_path)
    with pytest.raises(RuntimeError):
        with session_scope(factory) as session:
            UserRepository(session).add(
                User(
                    email="rollback@example.test",
                    password_hash="hash",
                    role="owner",
                    created_at="now",
                )
            )
            raise RuntimeError("force rollback")

    with Session(engine) as session:
        assert session.scalar(
            select(User).where(User.email == "rollback@example.test")
        ) is None
    engine.dispose()


def test_repositories_create_and_list_admin_records(tmp_path):
    engine, factory = make_factory(tmp_path)
    with session_scope(factory) as session:
        user = User(
            email="reviewer@example.test",
            password_hash="hash",
            role="tender_reviewer",
            created_at="now",
        )
        UserRepository(session).add(user)
        SourceRepository(session).add(
            Source(
                name="Official portal",
                country="Testland",
                url="https://example.test",
                enabled=True,
                reliability="unverified",
                created_at="now",
                updated_at="now",
            )
        )
        AuditLogRepository(session).add(
            AuditLog(
                actor_id=user.id,
                action="source.create",
                target="source:1",
                outcome="success",
                created_at="now",
            )
        )
        TenderReviewRepository(session).add(
            TenderReviewQueue(
                title="Road maintenance",
                country="Testland",
                source_url="https://example.test/tender/1",
                review_status="pending",
                created_at="now",
                updated_at="now",
            )
        )

    with Session(engine) as session:
        assert len(SourceRepository(session).list_enabled()) == 1
        pending = TenderReviewRepository(session).list_pending()
        assert len(pending) == 1
        assert pending[0].title == "Road maintenance"
        assert session.scalar(select(AuditLog)).action == "source.create"
    engine.dispose()


def test_pending_limit_is_bounded(tmp_path):
    engine, factory = make_factory(tmp_path)
    with Session(engine) as session:
        with pytest.raises(ValueError):
            TenderReviewRepository(session).list_pending(501)
    engine.dispose()


def test_source_repository_updates_and_reports_missing_source(tmp_path):
    engine, factory = make_factory(tmp_path)
    with session_scope(factory) as session:
        repository = SourceRepository(session)
        source = repository.add(
            Source(
                name="Initial name",
                country="Testland",
                url="https://example.test/source",
                enabled=True,
                reliability="unverified",
                created_at="now",
                updated_at="now",
            )
        )
        source_id = source.id

    with session_scope(factory) as session:
        repository = SourceRepository(session)
        changed = repository.update_fields(
            source_id,
            {"name": "Updated name", "enabled": False, "updated_at": "later"},
        )
        assert changed is not None
        assert changed.name == "Updated name"
        assert changed.enabled is False
        assert repository.get_by_id(source_id).updated_at == "later"
        assert repository.update_fields(99999, {"name": "Missing"}) is None
        assert [item.id for item in repository.list_all()] == [source_id]
    engine.dispose()


def test_source_repository_rejects_unapproved_fields(tmp_path):
    engine, factory = make_factory(tmp_path)
    with session_scope(factory) as session:
        with pytest.raises(ValueError):
            SourceRepository(session).update_fields(1, {"created_at": "changed"})
    engine.dispose()
