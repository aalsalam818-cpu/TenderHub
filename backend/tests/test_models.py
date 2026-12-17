import sqlalchemy as sa
from sqlalchemy import create_engine, inspect
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import AssistantIncident, Base, Source, TenderReviewQueue, User


def test_admin_schema_creates_expected_tables(tmp_path):
    engine = create_engine(f"sqlite:///{(tmp_path / 'schema.sqlite3').as_posix()}")
    Base.metadata.create_all(engine)
    names = set(inspect(engine).get_table_names())
    assert {"users", "audit_log", "sources", "tender_review_queue", "assistant_incidents"} <= names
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


def test_alembic_adopts_existing_legacy_sqlite_database_without_losing_rows(tmp_path, monkeypatch):
    import sqlite3
    from alembic import command
    from alembic.config import Config

    database = tmp_path / "legacy.sqlite3"
    connection = sqlite3.connect(database)
    connection.executescript("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL,
            active INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL
        );
        CREATE TABLE audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            actor_id INTEGER,
            action TEXT NOT NULL,
            target TEXT NOT NULL,
            outcome TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY(actor_id) REFERENCES users(id)
        );
        CREATE TABLE sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            country TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE,
            enabled INTEGER NOT NULL DEFAULT 1,
            reliability TEXT NOT NULL DEFAULT 'unverified',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE TABLE tender_review_queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_id INTEGER,
            title TEXT NOT NULL,
            country TEXT NOT NULL,
            source_url TEXT NOT NULL,
            published_at TEXT,
            review_status TEXT NOT NULL DEFAULT 'pending',
            reviewer_note TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY(source_id) REFERENCES sources(id)
        );
        INSERT INTO users(id,email,password_hash,role,active,created_at)
            VALUES(41,'owner@legacy.test','existing-password-hash','owner',1,'2026-01-02T03:04:05+00:00');
        INSERT INTO sources(id,name,country,url,enabled,reliability,created_at,updated_at)
            VALUES(17,'Legacy official portal','Testland','https://legacy.example.test',1,'verified','created','updated');
        INSERT INTO audit_log(id,actor_id,action,target,outcome,created_at)
            VALUES(29,41,'legacy.event','legacy:1','success','logged');
        INSERT INTO tender_review_queue(id,source_id,title,country,source_url,published_at,review_status,reviewer_note,created_at,updated_at)
            VALUES(53,17,'Existing tender','Testland','https://legacy.example.test/tender/53',NULL,'pending','','created','updated');
    """)
    connection.commit()
    connection.close()

    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{database.as_posix()}")
    config = Config("alembic.ini")
    command.upgrade(config, "head")
    command.upgrade(config, "head")  # Re-running the completed upgrade is safe.

    engine = create_engine(f"sqlite:///{database.as_posix()}")
    with engine.connect() as connection:
        assert connection.execute(sa.text("SELECT id,email,password_hash FROM users")).one() == (
            41, "owner@legacy.test", "existing-password-hash"
        )
        assert connection.execute(sa.text("SELECT id,name FROM sources")).one() == (
            17, "Legacy official portal"
        )
        assert connection.execute(sa.text("SELECT id,action FROM audit_log")).one() == (
            29, "legacy.event"
        )
        assert connection.execute(sa.text("SELECT id,title FROM tender_review_queue")).one() == (
            53, "Existing tender"
        )
        columns = {row[1] for row in connection.execute(sa.text("PRAGMA table_info(users)"))}
        assert "must_change_password" in columns
        assert "token_version" in columns
        assert connection.execute(sa.text("SELECT version_num FROM alembic_version")).scalar_one() == "0003_assistant_incidents"
    engine.dispose()
