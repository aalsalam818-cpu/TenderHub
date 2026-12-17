import importlib
import os
import sqlite3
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
def test_apply_migration_to_postgresql_uses_verified_backup_and_preserves_rows(tmp_path, monkeypatch):
    """Copy a real SQLite snapshot into an isolated PostgreSQL schema and verify IDs/sequences."""
    database_url = os.environ["TEST_POSTGRES_URL"]
    schema_name = "tenderhub_copy_" + uuid.uuid4().hex
    admin_engine = create_engine(database_url)
    destination_engine = None
    source_engine = None
    try:
        with admin_engine.begin() as connection:
            connection.exec_driver_sql(f'CREATE SCHEMA "{schema_name}"')
        scoped_url = database_url + f"?options=-csearch_path%3D{schema_name}"
        # env.py intentionally takes the runtime URL from DATABASE_URL;
        # set it to the isolated schema so Alembic migrates the same destination
        # that copy_database will inspect and populate.
        monkeypatch.setenv("DATABASE_URL", scoped_url)
        config = Config("alembic.ini")
        command.upgrade(config, "head")

        sqlite_path = tmp_path / "migration-source.sqlite3"
        backup_path = tmp_path / "migration-backup.sqlite3"
        source_engine = sa.create_engine(f"sqlite:///{sqlite_path}")
        Base.metadata.create_all(source_engine)
        with source_engine.begin() as connection:
            connection.execute(sa.text(
                "INSERT INTO users (email, password_hash, role, active, must_change_password, created_at) "
                "VALUES ('owner@example.com', 'preserved-hash', 'owner', 1, 0, '2026-12-17T00:00:00+00:00')"
            ))
            connection.execute(sa.text(
                "INSERT INTO sources (name, country, url, enabled, reliability, created_at, updated_at) "
                "VALUES ('Verified source', 'Testland', 'https://example.com/tenders', 1, "
                "'verified', 'created', 'updated')"
            ))
            connection.execute(sa.text(
                "INSERT INTO audit_log (actor_id, action, target, outcome, created_at) "
                "VALUES (1, 'source.create', 'source:1', 'success', 'audit-time')"
            ))
            connection.execute(sa.text(
                "INSERT INTO tender_review_queue (source_id, title, country, source_url, published_at, "
                "review_status, reviewer_note, created_at, updated_at) VALUES "
                "(1, 'Preserved tender', 'Testland', 'https://example.com/tenders/1', NULL, "
                "'pending', 'original note', 'created', 'updated')"
            ))

        result = copy_database(
            f"sqlite:///{sqlite_path}",
            scoped_url,
            apply=True,
            backup_path=str(backup_path),
        )
        assert result["copied"] is True
        assert result["source_counts"] == {
            "users": 1, "sources": 1, "audit_log": 1, "tender_review_queue": 1
        }
        assert result["copied_counts"] == result["source_counts"]
        assert backup_path.is_file()

        destination_engine = create_engine(scoped_url)
        with destination_engine.begin() as connection:
            assert connection.execute(sa.text(
                "SELECT email, password_hash FROM users WHERE id = 1"
            )).one() == ("owner@example.com", "preserved-hash")
            assert connection.execute(sa.text(
                "SELECT name, reliability FROM sources WHERE id = 1"
            )).one() == ("Verified source", "verified")
            assert connection.execute(sa.text(
                "SELECT action, actor_id FROM audit_log WHERE id = 1"
            )).one() == ("source.create", 1)
            assert connection.execute(sa.text(
                "SELECT title, reviewer_note FROM tender_review_queue WHERE id = 1"
            )).one() == ("Preserved tender", "original note")

            next_id = connection.execute(sa.text(
                "INSERT INTO users (email, password_hash, role, active, must_change_password, created_at) "
                "VALUES ('next@example.com', 'next-hash', 'support', true, false, 'next-time') RETURNING id"
            )).scalar_one()
            assert next_id > 1

        backup_engine = sa.create_engine(f"sqlite:///{backup_path}")
        try:
            with backup_engine.connect() as backup_connection:
                assert backup_connection.scalar(sa.text("SELECT COUNT(*) FROM users")) == 1
                assert backup_connection.scalar(sa.text("SELECT COUNT(*) FROM tender_review_queue")) == 1
        finally:
            backup_engine.dispose()

        # Prove the verified backup can be restored into a fresh SQLite database.
        restored_path = tmp_path / "migration-restored.sqlite3"
        backup_connection = sqlite3.connect(str(backup_path))
        restored_connection = sqlite3.connect(str(restored_path))
        try:
            backup_connection.backup(restored_connection)
            assert restored_connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            restored_counts = {
                table: restored_connection.execute(
                    f'SELECT COUNT(*) FROM "{table}"'
                ).fetchone()[0]
                for table in ("users", "sources", "audit_log", "tender_review_queue")
            }
            assert restored_counts == {
                "users": 1, "sources": 1, "audit_log": 1, "tender_review_queue": 1
            }
            assert restored_connection.execute(
                "SELECT email FROM users WHERE id = 1"
            ).fetchone()[0] == "owner@example.com"
            assert restored_connection.execute(
                "SELECT title FROM tender_review_queue WHERE id = 1"
            ).fetchone()[0] == "Preserved tender"
        finally:
            restored_connection.close()
            backup_connection.close()
    finally:
        if destination_engine is not None:
            destination_engine.dispose()
        if source_engine is not None:
            source_engine.dispose()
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

            readiness = client.get("/ready")
            assert readiness.status_code == 200
            assert readiness.json() == {"status": "ready", "checks": {"database": "ok", "authentication": "configured"}}

            # Owner diagnostics must run against this isolated PostgreSQL schema.
            diagnostics = client.get("/admin/assistant/diagnostics", headers=headers)
            assert diagnostics.status_code == 200
            diagnostic_data = diagnostics.json()
            assert diagnostic_data["status"] == "ok"
            assert diagnostic_data["mode"] == "read_only"
            assert diagnostic_data["database"] == {"engine": "postgresql", "reachable": True}
            assert diagnostic_data["sources"] == {
                "total": 0,
                "enabled": 0,
                "by_reliability": {},
            }
            assert diagnostic_data["tenders"]["total"] == 0
            assert diagnostic_data["tenders"]["pending_review"] == 0
            assert diagnostic_data["tenders"]["by_status"] == {}
            assert diagnostic_data["checks"] == [
                {"name": "database_connection", "status": "ok"},
                {"name": "source_inventory", "status": "ok"},
                {"name": "tender_review_queue", "status": "ok"},
            ]
            assert diagnostic_data["automation"] == {
                "monitoring_active": False,
                "automatic_repairs_active": False,
                "notifications_active": False,
            }
            assert client.get("/admin/assistant/diagnostics").status_code == 401

            incident = client.post("/admin/assistant/incidents", headers=headers, json={
                "severity": "critical",
                "title": "PostgreSQL incident test",
                "summary": "Integration test for durable owner incident records.",
                "suggested_action": "Inspect database service health before any repair.",
                "approval_required": False,
            })
            assert incident.status_code == 201
            incident_id = incident.json()["id"]
            assert incident.json()["execution_performed"] is False
            listed_incidents = client.get("/admin/assistant/incidents", headers=headers)
            assert listed_incidents.status_code == 200
            assert listed_incidents.json()[0]["id"] == incident_id
            assert client.patch(
                f"/admin/assistant/incidents/{incident_id}",
                headers=headers,
                json={"status": "acknowledged"},
            ).json()["status"] == "acknowledged"
            assert client.get("/admin/assistant/incidents").status_code == 401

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
            assert client.get("/auth/me", headers=staff_headers).status_code == 401
            renewed = client.post("/auth/login", json={
                "email": "reviewer@example.com",
                "password": "a-long-permanent-staff-password",
            })
            assert renewed.status_code == 200
            staff_headers = {"Authorization": f"Bearer {renewed.json()['access_token']}"}
            assert client.get("/admin/tenders", headers=staff_headers).status_code == 200
            assert client.get("/admin/assistant/diagnostics", headers=staff_headers).status_code == 403
            assert client.get("/admin/sources", headers=staff_headers).status_code == 403
            assert client.get("/admin/audit", headers=staff_headers).status_code == 403
            assert client.post("/admin/staff", headers=staff_headers, json={
                "email": "escalation@example.com",
                "temporary_password": "another-long-temporary-password",
                "role": "support",
            }).status_code == 403

            # Owner-only staff lifecycle management must also work on PostgreSQL.
            staff_id = created_staff.json()["id"]
            listed_staff = client.get("/admin/staff", headers=headers)
            assert listed_staff.status_code == 200
            staff_record = next(item for item in listed_staff.json() if item["id"] == staff_id)
            assert staff_record["active"] is True
            assert "password_hash" not in staff_record
            assert "token_version" not in staff_record

            assert client.get("/admin/staff", headers=staff_headers).status_code == 403
            self_id = client.get("/auth/me", headers=headers).json()["id"]
            assert client.patch(
                f"/admin/staff/{self_id}/status",
                headers=headers,
                json={"active": False},
            ).status_code == 400

            disabled = client.patch(
                f"/admin/staff/{staff_id}/status",
                headers=headers,
                json={"active": False},
            )
            assert disabled.status_code == 200
            assert disabled.json()["active"] is False
            assert client.get("/auth/me", headers=staff_headers).status_code == 401
            assert client.post("/auth/login", json={
                "email": "reviewer@example.com",
                "password": "a-long-permanent-staff-password",
            }).status_code == 401

            enabled = client.patch(
                f"/admin/staff/{staff_id}/status",
                headers=headers,
                json={"active": True},
            )
            assert enabled.status_code == 200
            assert enabled.json()["active"] is True
            # Re-enabling the account does not revive any token issued before disable.
            assert client.get("/auth/me", headers=staff_headers).status_code == 401
            fresh_staff_login = client.post("/auth/login", json={
                "email": "reviewer@example.com",
                "password": "a-long-permanent-staff-password",
            })
            assert fresh_staff_login.status_code == 200

            final_actions = [
                event["action"] for event in client.get("/admin/audit", headers=headers).json()
            ]
            assert "staff.create" in final_actions
            assert "staff.disable" in final_actions
            assert "staff.enable" in final_actions
    finally:
        if app_module is not None:
            app_module.source_read_engine.dispose()
        with admin_engine.begin() as connection:
            connection.exec_driver_sql(f'DROP SCHEMA IF EXISTS "{schema_name}" CASCADE')
        admin_engine.dispose()
