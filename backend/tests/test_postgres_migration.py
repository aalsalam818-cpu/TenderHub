import os
import uuid

from sqlalchemy import create_engine

from app.models import Base
from scripts.migrate_sqlite_to_postgres import copy_database

import pytest
import sqlalchemy as sa
from alembic import command
from alembic.config import Config
from sqlalchemy.exc import IntegrityError


@pytest.mark.skipif(not os.getenv("TEST_POSTGRES_URL"), reason="PostgreSQL CI service is not configured")
def test_alembic_upgrade_on_postgresql(tmp_path, monkeypatch):
    database_url = os.environ["TEST_POSTGRES_URL"]
    monkeypatch.setenv("DATABASE_URL", database_url)

    config = Config("alembic.ini")
    command.upgrade(config, "head")
    command.upgrade(config, "head")  # A second upgrade must be a no-op.

    engine = sa.create_engine(database_url)
    try:
        inspector = sa.inspect(engine)
        assert {"users", "audit_log", "sources", "tender_review_queue", "alembic_version"} <= set(
            inspector.get_table_names()
        )
        index_names = {item["name"] for item in inspector.get_indexes("users")}
        assert "uq_users_email_lower" in index_names

        with engine.begin() as connection:
            connection.execute(
                sa.text(
                    "INSERT INTO users (email, password_hash, role, active, "
                    "must_change_password, created_at) "
                    "VALUES (:email, :password_hash, :role, true, false, :created_at)"
                ),
                {
                    "email": "Owner@Example.test",
                    "password_hash": "test-hash",
                    "role": "owner",
                    "created_at": "2026-12-17T00:00:00+00:00",
                },
            )
            with pytest.raises(IntegrityError):
                with connection.begin_nested():
                    connection.execute(
                        sa.text(
                            "INSERT INTO users (email, password_hash, role, active, "
                            "must_change_password, created_at) "
                            "VALUES (:email, :password_hash, :role, true, false, :created_at)"
                        ),
                        {
                            "email": "owner@example.test",
                            "password_hash": "another-hash",
                            "role": "administrator",
                            "created_at": "2026-12-17T00:00:00+00:00",
                        },
                    )
    finally:
        engine.dispose()



@pytest.mark.skipif(not os.getenv("TEST_POSTGRES_URL"), reason="PostgreSQL CI service is not configured")
def test_sqlite_schema_is_compatible_with_migrated_postgresql(tmp_path, monkeypatch):
    """Exercise the real SQLite-to-PostgreSQL schema gate against PostgreSQL."""
    database_url = os.environ["TEST_POSTGRES_URL"]
    schema_name = "tenderhub_migration_" + uuid.uuid4().hex
    admin_engine = create_engine(database_url)
    try:
        with admin_engine.begin() as connection:
            connection.exec_driver_sql(f'CREATE SCHEMA "{schema_name}"')
        scoped_url = database_url + f"?options=-csearch_path%3D{schema_name}"
        monkeypatch.setenv("DATABASE_URL", scoped_url)
        config = Config("alembic.ini")
        config.set_main_option("sqlalchemy.url", scoped_url.replace("%", "%%"))
        command.upgrade(config, "head")

        sqlite_path = tmp_path / "legacy.sqlite3"
        sqlite_engine = sa.create_engine(f"sqlite:///{sqlite_path}")
        Base.metadata.create_all(sqlite_engine)
        sqlite_engine.dispose()

        result = copy_database(
            f"sqlite:///{sqlite_path}",
            scoped_url,
            apply=False,
        )
        assert result["mode"] == "dry-run"
        assert result["destination_empty"] is True
        assert result["copied"] is False
    finally:
        with admin_engine.begin() as connection:
            connection.exec_driver_sql(f'DROP SCHEMA IF EXISTS "{schema_name}" CASCADE')
        admin_engine.dispose()
