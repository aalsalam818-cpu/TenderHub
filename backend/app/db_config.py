"""Database engine configuration for the staged PostgreSQL migration.

This module is intentionally not wired into the existing API routes yet.
The current routes still use sqlite3 directly; switching the environment
variable alone would not migrate them. Integration happens in a later,
separately tested change.
"""
from __future__ import annotations

import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


def database_url_from_environment() -> str:
    """Return DATABASE_URL when configured, otherwise local SQLite for development."""
    configured = os.getenv("DATABASE_URL", "").strip()
    if configured:
        return configured
    path = Path(os.getenv("DATABASE_PATH", "tenderhub.sqlite3")).expanduser().resolve()
    return f"sqlite:///{path.as_posix()}"


def create_database_engine(database_url: str | None = None) -> Engine:
    """Create an engine with safe SQLite test settings and PostgreSQL pre-ping."""
    url = database_url or database_url_from_environment()
    if url.startswith("sqlite:"):
        return create_engine(url, connect_args={"check_same_thread": False})
    if url.startswith(("postgresql://", "postgresql+psycopg://")):
        return create_engine(url, pool_pre_ping=True, pool_recycle=300)
    raise ValueError("DATABASE_URL must use SQLite for local tests or PostgreSQL for hosted environments")


def is_postgresql_url(database_url: str) -> bool:
    return database_url.startswith(("postgresql://", "postgresql+psycopg://"))
