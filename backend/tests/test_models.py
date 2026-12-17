from sqlalchemy import create_engine, inspect
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Base, Source, TenderReviewQueue, User


def test_admin_schema_creates_expected_tables(tmp_path):
    engine = create_engine(f"sqlite:///{(tmp_path / 'schema.sqlite3').as_posix()}")
    Base.metadata.create_all(engine)
    names = set(inspect(engine).get_table_names())
    assert {"users", "audit_log", "sources", "tender_review_queue"} <= names
    engine.dispose()


def test_schema_enforces_role_and_source_reliability_constraints(tmp_path):
    engine = create_engine(f"sqlite:///{(tmp_path / 'constraints.sqlite3').as_posix()}")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(User(email="owner@example.test", password_hash="hash", role="owner", created_at="now"))
        session.commit()
        session.add(User(email="bad@example.test", password_hash="hash", role="superuser", created_at="now"))
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
        else:
            raise AssertionError("Invalid user role was accepted")
        session.add(Source(name="Test source", country="Testland", url="https://example.test", reliability="invented", created_at="now", updated_at="now"))
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
        else:
            raise AssertionError("Invalid source reliability was accepted")
    engine.dispose()


def test_schema_enforces_tender_review_status_constraint(tmp_path):
    engine = create_engine(f"sqlite:///{(tmp_path / 'review.sqlite3').as_posix()}")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(TenderReviewQueue(title="Test tender", country="Testland", source_url="https://example.test/tender", review_status="fake", created_at="now", updated_at="now"))
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
        else:
            raise AssertionError("Invalid review status was accepted")
    engine.dispose()

def test_alembic_upgrade_creates_all_admin_tables(tmp_path, monkeypatch):
    from alembic import command
    from alembic.config import Config

    database = tmp_path / "alembic.sqlite3"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{database.as_posix()}")
    config = Config("alembic.ini")
    command.upgrade(config, "head")

    engine = create_engine(f"sqlite:///{database.as_posix()}")
    names = set(inspect(engine).get_table_names())
    assert {"users", "audit_log", "sources", "tender_review_queue", "alembic_version"} <= names
    engine.dispose()



def test_email_uniqueness_is_case_insensitive(tmp_path):
    engine = create_engine(f"sqlite:///{(tmp_path / 'email-case.sqlite3').as_posix()}")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(User(email="Owner@Example.test", password_hash="hash", role="owner", created_at="now"))
        session.commit()
        session.add(User(email="owner@example.test", password_hash="hash", role="administrator", created_at="now"))
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
        else:
            raise AssertionError("Case-insensitive duplicate email was accepted")
    engine.dispose()
