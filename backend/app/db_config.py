"""Database engine configuration for the staged PostgreSQL migration.

The API routes still use the legacy sqlite3 layer. Do not set DATABASE_URL
to PostgreSQL until the routes have been migrated and dual-engine tests pass.
"""
from __future__ import annotations

import os
from pathlib import Path

from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine


def database_url_from_environment() -> str:
    """Return DATABASE_URL when configured, otherwise local SQLite for development."""
    configured = os.getenv("DATABASE_URL", "").strip()
    if configured:
        return configured
    path = Path(os.getenv("DATABASE_PATH", "tenderhub.sqlite3")).expanduser().resolve()
    return f"sqlite:///{path.as_posix()}"


def create_database_engine(database_url: str | None = None) -> Engine:
    """Create an engine with SQLite foreign keys and PostgreSQL connection checks."""
    url = database_url or database_url_from_environment()
    if url.startswith("sqlite:"):
        engine = create_engine(url, connect_args={"check_same_thread": False})

        @event.listens_for(engine, "connect")
        def _enable_sqlite_foreign_keys(dbapi_connection, _connection_record):
            # PRAGMA foreign_keys is connection-local and must be enabled
            # for every pooled SQLite connection, before a transaction starts.
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()

        return engine
    if url.startswith(("postgresql://", "postgresql+psycopg://")):
        return create_engine(url, pool_pre_ping=True, pool_recycle=300)
    raise ValueError("DATABASE_URL must use SQLite for local tests or PostgreSQL for hosted environments")


def is_postgresql_url(database_url: str) -> bool:
    return database_url.startswith(("postgresql://", "postgresql+psycopg://"))
