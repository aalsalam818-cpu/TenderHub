import importlib
import os
import uuid

from fastapi.testclient import TestClient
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
                    "email": "Owner@Example.com",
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
                            "email": "owner@example.com",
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


@pytest.mark.skipif(not os.getenv("TEST_POSTGRES_URL"), reason="PostgreSQL CI service is not configured")
def test_admin_api_routes_start_and_run_on_postgresql(monkeypatch):
    """Run owner, source, tender-review and audit routes against an isolated PostgreSQL schema."""
    database_url = os.environ["TEST_POSTGRES_URL"]
    schema_name = "tenderhub_api_" + uuid.uuid4().hex
    admin_engine = create_engine(database_url)
    app_module = None
    try:
        with admin_engine.begin() as connection:
            connection.exec_driver_sql(f'CREATE SCHEMA "{schema_name}"')
        scoped_url = database_url + f"?options=-csearch_path%3D{schema_name}"
        monkeypatch.setenv("DATABASE_URL", scoped_url)
        monkeypatch.setenv("JWT_SECRET", "test-only-secret-that-is-long-enough")
        monkeypatch.setenv("OWNER_EMAIL", "owner@example.com")
        monkeypatch.setenv("OWNER_PASSWORD", "a-long-test-owner-password")

        from app import main
        app_module = importlib.reload(main)
        with TestClient(app_module.app) as client:
            login = client.post("/auth/login", json={
                "email": "OWNER@EXAMPLE.COM",
                "password": "a-long-test-owner-password",
            })
            assert login.status_code == 200
            headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

            overview = client.get("/admin/overview", headers=headers)
            assert overview.status_code == 200
            assert overview.json()["users"] == 1

            source = client.post("/admin/sources", headers=headers, json={
                "name": "PostgreSQL test source",
                "country": "Testland",
                "url": "https://postgres.example.test/tenders",
            })
            assert source.status_code == 201

            tender = client.post("/admin/tenders/queue", headers=headers, json={
                "source_id": source.json()["id"],
                "title": "PostgreSQL integration tender",
                "country": "Testland",
                "source_url": "https://postgres.example.test/tenders/1",
            })
            assert tender.status_code == 201

            reviewed = client.patch(
                f"/admin/tenders/{tender.json()['id']}/review",
                headers=headers,
                json={"review_status": "approved", "reviewer_note": "Verified in integration test"},
            )
            assert reviewed.status_code == 200
            assert reviewed.json()["review_status"] == "approved"

            actions = [event["action"] for event in client.get("/admin/audit", headers=headers).json()]
            assert "source.create" in actions
            assert "tender.queue" in actions
            assert "tender.approved" in actions

            # Owner can create staff, but the new role remains narrowly scoped.
            created_staff = client.post("/admin/staff", headers=headers, json={
                "email": "reviewer@example.com",
                "temporary_password": "a-long-temporary-staff-password",
                "role": "tender_reviewer",
            })
            assert created_staff.status_code == 201

            staff_login = client.post("/auth/login", json={
                "email": "reviewer@example.com",
                "password": "a-long-temporary-staff-password",
            })
            assert staff_login.status_code == 200
            assert staff_login.json()["must_change_password"] is True
            staff_headers = {"Authorization": f"Bearer {staff_login.json()['access_token']}"}

            changed = client.post("/auth/change-password", headers=staff_headers, json={
                "current_password": "a-long-temporary-staff-password",
                "new_password": "a-long-permanent-staff-password",
            })
            assert changed.status_code == 200
            assert client.get("/admin/tenders", headers=staff_headers).status_code == 200
            assert client.get("/admin/sources", headers=staff_headers).status_code == 403
            assert client.get("/admin/audit", headers=staff_headers).status_code == 403
            assert client.post("/admin/staff", headers=staff_headers, json={
                "email": "escalation@example.com",
                "temporary_password": "another-long-temporary-password",
                "role": "support",
            }).status_code == 403
    finally:
        if app_module is not None:
            app_module.source_read_engine.dispose()
        with admin_engine.begin() as connection:
            connection.exec_driver_sql(f'DROP SCHEMA IF EXISTS "{schema_name}" CASCADE')
        admin_engine.dispose()
