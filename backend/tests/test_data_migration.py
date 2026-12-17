import sqlite3

import pytest
from sqlalchemy import create_engine, text

from app.models import Base
from scripts.migrate_sqlite_to_postgres import copy_database, _table_schema_signature


def make_database(path):
    engine = create_engine(f"sqlite:///{path}")
    Base.metadata.create_all(engine)
    with engine.begin() as connection:
        connection.execute(
            text(
                "INSERT INTO users (email, password_hash, role, active, "
                "must_change_password, created_at) "
                "VALUES ('owner@example.test', 'hash', 'owner', 1, 0, 'now')"
            )
        )
        connection.execute(
            text(
                "INSERT INTO sources (name, country, url, enabled, reliability, created_at, updated_at) "
                "VALUES ('Official source', 'Testland', 'https://example.test', 1, 'unverified', 'now', 'now')"
            )
        )
        connection.execute(
            text(
                "INSERT INTO audit_log (actor_id, action, target, outcome, created_at) "
                "VALUES (1, 'source.create', 'source:1', 'success', 'now')"
            )
        )
        connection.execute(
            text(
                "INSERT INTO tender_review_queue (source_id, title, country, source_url, "
                "published_at, review_status, reviewer_note, created_at, updated_at) "
                "VALUES (1, 'Test tender', 'Testland', 'https://example.test/tender/1', "
                "NULL, 'pending', '', 'now', 'now')"
            )
        )
    engine.dispose()


def test_migration_dry_run_does_not_change_source_or_destination(tmp_path):
    source = tmp_path / "source.sqlite3"
    destination = tmp_path / "destination.sqlite3"
    make_database(source)
    Base.metadata.create_all(create_engine(f"sqlite:///{destination}"))

    result = copy_database(
        f"sqlite:///{source}",
        f"sqlite:///{destination}",
    )

    assert result["mode"] == "dry-run"
    assert result["copied"] is False
    assert result["source_counts"] == {
        "users": 1, "sources": 1, "audit_log": 1, "tender_review_queue": 1
    }
    with sqlite3.connect(destination) as connection:
        assert connection.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0


def test_migration_apply_requires_backup_and_preserves_rows(tmp_path):
    source = tmp_path / "source.sqlite3"
    destination = tmp_path / "destination.sqlite3"
    backup = tmp_path / "backup.sqlite3"
    make_database(source)
    Base.metadata.create_all(create_engine(f"sqlite:///{destination}"))

    with pytest.raises(ValueError, match="--backup"):
        copy_database(f"sqlite:///{source}", f"sqlite:///{destination}", apply=True)

    result = copy_database(
        f"sqlite:///{source}",
        f"sqlite:///{destination}",
        apply=True,
        backup_path=str(backup),
    )

    assert result["copied"] is True
    assert backup.is_file()
    with sqlite3.connect(destination) as connection:
        assert connection.execute("SELECT email FROM users").fetchone()[0] == "owner@example.test"
        assert connection.execute("SELECT title FROM tender_review_queue").fetchone()[0] == "Test tender"


def test_migration_refuses_non_empty_destination(tmp_path):
    source = tmp_path / "source.sqlite3"
    destination = tmp_path / "destination.sqlite3"
    make_database(source)
    make_database(destination)

    with pytest.raises(RuntimeError, match="existing rows"):
        copy_database(f"sqlite:///{source}", f"sqlite:///{destination}")



def test_migration_refuses_to_overwrite_existing_backup(tmp_path):
    source = tmp_path / "source.sqlite3"
    destination = tmp_path / "destination.sqlite3"
    backup = tmp_path / "backup.sqlite3"
    make_database(source)
    Base.metadata.create_all(create_engine(f"sqlite:///{destination}"))
    backup.write_bytes(b"keep this existing backup")

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        copy_database(
            f"sqlite:///{source}",
            f"sqlite:///{destination}",
            apply=True,
            backup_path=str(backup),
        )

    assert backup.read_bytes() == b"keep this existing backup"
    with sqlite3.connect(destination) as connection:
        assert connection.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0



def test_dry_run_does_not_create_missing_source_or_destination(tmp_path):
    source = tmp_path / "missing-source.sqlite3"
    destination = tmp_path / "missing-destination.sqlite3"

    with pytest.raises(FileNotFoundError, match="source database not found"):
        copy_database(f"sqlite:///{source}", f"sqlite:///{destination}")

    assert not source.exists()
    assert not destination.exists()


def test_migration_rejects_same_sqlite_file_as_source_and_destination(tmp_path):
    source = tmp_path / "source.sqlite3"
    make_database(source)

    with pytest.raises(ValueError, match="must be different"):
        copy_database(f"sqlite:///{source}", f"sqlite:///{source}")

    with sqlite3.connect(source) as connection:
        assert connection.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 1

def test_migration_refuses_backup_path_equal_to_sqlite_destination(tmp_path):
    source = tmp_path / "source.sqlite3"
    destination = tmp_path / "destination.sqlite3"
    make_database(source)
    Base.metadata.create_all(create_engine(f"sqlite:///{destination}"))

    with pytest.raises(ValueError, match="Backup path must be different from the SQLite destination"):
        copy_database(
            f"sqlite:///{source}",
            f"sqlite:///{destination}",
            apply=True,
            backup_path=str(destination),
        )

    with sqlite3.connect(destination) as connection:
        assert connection.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0
    with sqlite3.connect(source) as connection:
        assert connection.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 1

def test_migration_refuses_sqlite_source_with_foreign_key_violations(tmp_path):
    source = tmp_path / "source.sqlite3"
    destination = tmp_path / "destination.sqlite3"
    make_database(source)
    Base.metadata.create_all(create_engine(f"sqlite:///{destination}"))
    with sqlite3.connect(source) as connection:
        connection.execute(
            "INSERT INTO audit_log (actor_id, action, target, outcome, created_at) "
            "VALUES (999, 'invalid.actor', 'test', 'failure', 'now')"
        )

    with pytest.raises(RuntimeError, match="SQLite source has foreign-key violations"):
        copy_database(f"sqlite:///{source}", f"sqlite:///{destination}")

    with sqlite3.connect(destination) as connection:
        assert connection.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0




def test_schema_signature_rejects_same_columns_with_different_type(tmp_path):
    expected_path = tmp_path / "expected.sqlite3"
    different_path = tmp_path / "different.sqlite3"
    expected_engine = create_engine(f"sqlite:///{expected_path}")
    Base.metadata.create_all(expected_engine)
    different_engine = create_engine(f"sqlite:///{different_path}")
    with different_engine.begin() as connection:
        connection.execute(text("""
            CREATE TABLE sources (
                id INTEGER NOT NULL PRIMARY KEY,
                name VARCHAR(160) NOT NULL,
                country VARCHAR(100) NOT NULL,
                url INTEGER NOT NULL UNIQUE,
                enabled TEXT NOT NULL DEFAULT '1',
                reliability VARCHAR(20) NOT NULL DEFAULT 'unverified',
                created_at VARCHAR(40) NOT NULL,
                updated_at VARCHAR(40) NOT NULL,
                CONSTRAINT ck_sources_reliability
                CHECK (reliability IN ('unverified','verified','degraded','blocked'))
            )
        """))

    assert _table_schema_signature(expected_engine, "sources") != _table_schema_signature(
        different_engine, "sources"
    )
    expected_engine.dispose()
    different_engine.dispose()



def test_legacy_sqlite_nocase_email_schema_matches_orm_unique_index(tmp_path):
    legacy_engine = create_engine(f"sqlite:///{tmp_path / 'legacy.sqlite3'}")
    orm_engine = create_engine(f"sqlite:///{tmp_path / 'orm.sqlite3'}")
    with legacy_engine.begin() as connection:
        connection.execute(text("""
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN
                    ('owner','administrator','source_manager','tender_reviewer','support','auditor')),
                active INTEGER NOT NULL DEFAULT 1,
                must_change_password INTEGER NOT NULL DEFAULT 0,
                token_version INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )
        """))
    Base.metadata.create_all(orm_engine)

    assert _table_schema_signature(legacy_engine, "users") == _table_schema_signature(
        orm_engine, "users"
    )

    legacy_engine.dispose()
    orm_engine.dispose()
