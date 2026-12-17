"""SQLAlchemy session lifecycle used by TenderHub API routes.

Sessions are created from the configured engine and use explicit transaction
boundaries so route operations commit together or roll back on failure.
"""
from __future__ import annotations

from collections.abc import Generator
from contextlib import contextmanager

from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.db_config import create_database_engine, database_url_from_environment


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    """Build sessions bound to an explicitly supplied engine."""
    return sessionmaker(
        bind=engine,
        class_=Session,
        autoflush=False,
        expire_on_commit=False,
    )


def create_configured_session_factory() -> sessionmaker[Session]:
    """Create an engine and session factory from the current environment."""
    return create_session_factory(
        create_database_engine(database_url_from_environment())
    )


@contextmanager
def session_scope(factory: sessionmaker[Session]) -> Generator[Session, None, None]:
    """Provide one transaction; commit on success and rollback on failure."""
    session = factory()
    try:
        with session.begin():
            yield session
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def get_session(factory: sessionmaker[Session]) -> Generator[Session, None, None]:
    """FastAPI-compatible dependency yielding a session with safe cleanup."""
    session = factory()
    try:
        yield session
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
