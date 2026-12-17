"""Conservative, explicit SQLite -> PostgreSQL data copy utility.

Default mode is dry-run. A real copy requires --apply and --backup.
It never deletes or modifies the SQLite source and refuses a non-empty
PostgreSQL destination. Schema differences are a hard error.
"""
from __future__ import annotations

import argparse
import os
import re
import sqlite3
from pathlib import Path
from typing import Any

from sqlalchemy import Boolean, MetaData, Table, create_engine, inspect, insert, text
from sqlalchemy.engine import Engine

TABLE_ORDER = ("users", "sources", "audit_log", "tender_review_queue")


def _table_columns(engine: Engine, table: str) -> list[str]:
    return [column["name"] for column in inspect(engine).get_columns(table)]


def _table_schema_signature(engine: Engine, table: str) -> dict[str, Any]:
    """Describe structural schema, not just column names, across SQLite/PostgreSQL."""
    inspector = inspect(engine)
    primary_key = tuple(inspector.get_pk_constraint(table).get("constrained_columns") or ())
    columns = []
    for column in inspector.get_columns(table):
        column_type = column["type"]
        affinity = getattr(column_type, "_type_affinity", type(column_type))
        # The legacy SQLite schema uses TEXT/INTEGER while SQLAlchemy's
        # PostgreSQL schema uses VARCHAR/BOOLEAN for equivalent fields.
        # Normalize only these known portable representations; all other
        # type-family differences remain a hard mismatch.
        if column["name"] in {"active", "must_change_password", "enabled"}:
            type_family = "boolean"
        elif affinity.__name__ in {"String", "Text", "Unicode", "UnicodeText"}:
            type_family = "string"
        else:
            type_family = affinity.__name__
        columns.append((
            column["name"],
            type_family,
            # SQLite reports INTEGER PRIMARY KEY as nullable in some reflection
            # paths, although it auto-generates a non-null rowid primary key.
            False if column["name"] in primary_key else bool(column.get("nullable", True)),
            # SQLite INTEGER PRIMARY KEY auto-generates rowids; PostgreSQL
            # represents the equivalent behavior with a sequence default.
            False if column["name"] in primary_key and type_family == "Integer"
            else column.get("default") is not None,
        ))
    foreign_keys = tuple(sorted(
        (
            tuple(fk.get("constrained_columns") or ()),
            fk.get("referred_table"),
            tuple(fk.get("referred_columns") or ()),
            (fk.get("options") or {}).get("ondelete"),
            (fk.get("options") or {}).get("onupdate"),
        )
        for fk in inspector.get_foreign_keys(table)
    ))
    unique_constraints = set()
    unique_expressions = set()
    for constraint in inspector.get_unique_constraints(table):
        names = constraint.get("column_names") or ()
        if names and all(name is not None for name in names):
            unique_constraints.add(tuple(sorted(names)))
    for index in inspector.get_indexes(table):
        if not index.get("unique"):
            continue
        names = index.get("column_names") or ()
        if names and all(name is not None for name in names):
            unique_constraints.add(tuple(sorted(names)))
        else:
            for expression in index.get("expressions") or ():
                normalized_expression = "".join(str(expression).lower().split()).replace('"', "")
                # PostgreSQL reflects lower(email) as lower(email::text); this
                # implicit String cast does not change the uniqueness invariant.
                normalized_expression = normalized_expression.replace("::text", "")
                unique_expressions.add(normalized_expression)

    # The legacy SQLite users.email column is UNIQUE COLLATE NOCASE. PostgreSQL
    # represents that same invariant with a unique lower(email) expression index.
    # SQLite's inspector reports the former as a plain unique email index, so
    # inspect its index collation and normalize only that exact known case.
    if engine.dialect.name == "sqlite" and table == "users":
        with engine.connect() as connection:
            indexes = connection.exec_driver_sql('PRAGMA index_list("users")').mappings().all()
            for index in indexes:
                if not index["unique"]:
                    continue
                index_name = str(index["name"]).replace('"', '""')
                details = connection.exec_driver_sql(
                    f'PRAGMA index_xinfo("{index_name}")'
                ).mappings().all()
                key_columns = [
                    row for row in details
                    if row.get("key", 1) and row.get("name") == "email"
                ]
                if len(key_columns) == 1 and str(key_columns[0].get("coll") or "").upper() == "NOCASE":
                    unique_constraints.discard(("email",))
                    unique_expressions.add("lower(email)")

            # SQLite reflection may hide the SQL for a functional index.
            # Read sqlite_master to recognize this exact case-insensitive email
            # invariant without weakening checks for unrelated unique indexes.
            expression_indexes = connection.exec_driver_sql(
                "SELECT sql FROM sqlite_master "
                "WHERE type = 'index' AND tbl_name = ? AND sql IS NOT NULL",
                (table,),
            ).mappings().all()
            for index in expression_indexes:
                sql = "".join((index.get("sql") or "").lower().split()).replace('"', "")
                if "createuniqueindex" in sql and "lower(email)" in sql:
                    unique_expressions.add("lower(email)")
    checks = set()
    for constraint in inspector.get_check_constraints(table):
        sql = constraint.get("sqltext") or ""
        # SQLite renders enum checks as IN (...); PostgreSQL may render the
        # same constraint as = ANY(ARRAY[...]). Compare allowed values rather
        # than dialect-specific SQL syntax.
        values = tuple(re.findall(r"'((?:''|[^'])*)'", sql))
        if values:
            checks.add(("allowed-values", tuple(sorted(value.replace("''", "'") for value in values))))
        else:
            normalized = "".join(sql.lower().split()).replace('"', "").replace("`", "")
            checks.add(("sql", normalized))
    # Some SQLite versions do not expose inline column CHECK constraints
    # through get_check_constraints(). Recover the known legacy users.role
    # allowed-values check from sqlite_master so it is still compared strictly.
    if engine.dialect.name == "sqlite" and table == "users":
        with engine.connect() as connection:
            row = connection.exec_driver_sql(
                "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = ?",
                (table,),
            ).first()
        table_sql = (row[0] or "") if row else ""
        role_check = re.search(r"role\s+in\s*\(([^)]*)\)", table_sql, re.IGNORECASE)
        if role_check:
            values = tuple(re.findall(r"'((?:''|[^'])*)'", role_check.group(1)))
            if values:
                checks.add(("allowed-values", tuple(sorted(value.replace("''", "'") for value in values))))
    columns.sort(key=lambda column: column[0])
    return {
        "columns": tuple(columns),
        "primary_key": primary_key,
        "foreign_keys": foreign_keys,
        "unique_constraints": tuple(sorted(unique_constraints)),
        "unique_expressions": tuple(sorted(unique_expressions)),
        "checks": tuple(sorted(checks)),
    }


def _validate_sqlite_foreign_keys(engine: Engine, label: str) -> None:
    if engine.dialect.name != "sqlite":
        return
    with engine.connect() as connection:
        violations = connection.exec_driver_sql("PRAGMA foreign_key_check").fetchmany(10)
    if violations:
        details = "; ".join(str(tuple(row)) for row in violations)
        raise RuntimeError(f"{label} has foreign-key violations: {details}")


def _counts(engine: Engine) -> dict[str, int]:
    inspector = inspect(engine)
    present = set(inspector.get_table_names())
    missing = set(TABLE_ORDER) - present
    if missing:
        raise RuntimeError(f"Database is missing required tables: {', '.join(sorted(missing))}")
    with engine.connect() as connection:
        return {
            table: int(connection.scalar(text(f'SELECT COUNT(*) FROM "{table}"')) or 0)
            for table in TABLE_ORDER
        }


def _backup_sqlite(source_path: Path, backup_path: Path) -> None:
    if not source_path.is_file():
        raise FileNotFoundError(f"SQLite source database not found: {source_path}")
    if backup_path.exists():
        raise FileExistsError(f"Backup already exists; refusing to overwrite: {backup_path}")
    backup_path.parent.mkdir(parents=True, exist_ok=True)
    source = sqlite3.connect(str(source_path))
    target = None
    backup_created = False
    try:
        # Create the backup path exclusively so a race cannot overwrite a
        # file created after the existence check. Restrict permissions.
        descriptor = os.open(backup_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        os.close(descriptor)
        backup_created = True
        source_check = source.execute("PRAGMA integrity_check").fetchone()
        if not source_check or source_check[0] != "ok":
            raise RuntimeError("SQLite source failed integrity_check; backup was not created")
        target = sqlite3.connect(str(backup_path))
        source.backup(target)
        target_check = target.execute("PRAGMA integrity_check").fetchone()
        if not target_check or target_check[0] != "ok":
            raise RuntimeError("SQLite backup failed integrity_check")
        source_counts = {
            table: int(source.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0])
            for table in TABLE_ORDER
        }
        backup_counts = {
            table: int(target.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0])
            for table in TABLE_ORDER
        }
        if backup_counts != source_counts:
            raise RuntimeError("SQLite backup row-count verification failed")
    except Exception:
        if backup_created:
            if target is not None:
                target.close()
                target = None
            backup_path.unlink(missing_ok=True)
        raise
    finally:
        if target is not None:
            target.close()
        source.close()


def copy_database(source_url: str, destination_url: str, *, apply: bool = False,
                  backup_path: str | None = None) -> dict[str, Any]:
    if not source_url.startswith("sqlite:///"):
        raise ValueError("Source must be a local SQLite database URL")
    if not destination_url.startswith(("postgresql://", "postgresql+psycopg://", "sqlite:///")):
        raise ValueError("Destination must be PostgreSQL (SQLite is allowed only for isolated tests)")
    source_path = Path(source_url.removeprefix("sqlite:///")).expanduser().resolve()
    if not source_path.is_file():
        raise FileNotFoundError(f"SQLite source database not found: {source_path}")
    if backup_path:
        resolved_backup_path = Path(backup_path).expanduser().resolve()
        if resolved_backup_path == source_path:
            raise ValueError("Backup path must be different from the SQLite source")
    if destination_url.startswith("sqlite:///"):
        destination_path = Path(destination_url.removeprefix("sqlite:///")).expanduser().resolve()
        if destination_path == source_path:
            raise ValueError("Source and destination SQLite files must be different")
        if backup_path and resolved_backup_path == destination_path:
            raise ValueError("Backup path must be different from the SQLite destination")
        if not destination_path.is_file():
            raise FileNotFoundError(f"SQLite destination database not found: {destination_path}")
    source_engine = create_engine(source_url)
    destination_engine = create_engine(destination_url)
    backup_engine = None
    try:
        source_counts = _counts(source_engine)
        _validate_sqlite_foreign_keys(source_engine, "SQLite source")
        destination_inspector = inspect(destination_engine)
        destination_tables = set(destination_inspector.get_table_names()) - {"alembic_version"}
        required_tables = set(TABLE_ORDER) | {"assistant_incidents"}
        if destination_tables != required_tables:
            raise RuntimeError("Destination schema must contain the four data tables and the assistant incident ledger")
        destination_counts = _counts(destination_engine)
        with destination_engine.connect() as destination_connection:
            incident_rows = int(destination_connection.scalar(
                text("SELECT COUNT(*) FROM assistant_incidents")
            ) or 0)
        if any(destination_counts.values()) or incident_rows:
            raise RuntimeError("Destination contains existing rows; refusing to overwrite data")
        source_tables = set(inspect(source_engine).get_table_names())
        if "assistant_incidents" in source_tables:
            with source_engine.connect() as source_connection:
                source_incident_rows = int(source_connection.scalar(
                    text("SELECT COUNT(*) FROM assistant_incidents")
                ) or 0)
            if source_incident_rows:
                raise RuntimeError(
                    "SQLite source contains assistant incident history; export and review it separately before migration"
                )

        for table in TABLE_ORDER:
            source_signature = _table_schema_signature(source_engine, table)
            destination_signature = _table_schema_signature(destination_engine, table)
            if source_signature != destination_signature:
                differences = [
                    key for key in source_signature
                    if source_signature[key] != destination_signature[key]
                ]
                details = {
                    key: {"source": source_signature[key], "destination": destination_signature[key]}
                    for key in differences
                }
                raise RuntimeError(
                    f"Schema mismatch for table {table} in: {details!r}; "
                    "no data was copied"
                )

        if not apply:
            return {"mode": "dry-run", "source_counts": source_counts,
                    "destination_empty": True, "copied": False}

        if not backup_path:
            raise ValueError("--backup is required with --apply")
        resolved_backup_path = Path(backup_path).expanduser().resolve()
        _backup_sqlite(source_path, resolved_backup_path)
        # Copy from the verified backup, not the live source. This guarantees
        # that the imported rows are exactly the snapshot that was backed up,
        # even if another process writes to the source during migration.
        backup_engine = create_engine(f"sqlite:///{resolved_backup_path}")
        backup_counts = _counts(backup_engine)
        _validate_sqlite_foreign_keys(backup_engine, "SQLite backup")
        if backup_counts != source_counts:
            raise RuntimeError("Verified backup does not match the source row counts")
        for table in TABLE_ORDER:
            if _table_columns(backup_engine, table) != _table_columns(source_engine, table):
                raise RuntimeError(f"Backup schema mismatch for table {table}")

        copied: dict[str, int] = {}
        with destination_engine.begin() as destination:
            with backup_engine.connect() as source:
                for table in TABLE_ORDER:
                    rows = source.execute(text(f'SELECT * FROM "{table}"')).mappings().all()
                    if rows:
                        destination_table = Table(table, MetaData(), autoload_with=destination_engine)
                        boolean_columns = {
                            column.name for column in destination_table.columns
                            if isinstance(column.type, Boolean)
                        }
                        payload = []
                        for row in rows:
                            values = dict(row)
                            for column_name in boolean_columns:
                                if values.get(column_name) is not None:
                                    values[column_name] = bool(values[column_name])
                            payload.append(values)
                        destination.execute(insert(destination_table), payload)
                    copied[table] = len(rows)
            actual = {
                table: int(destination.scalar(text(f'SELECT COUNT(*) FROM "{table}"')) or 0)
                for table in TABLE_ORDER
            }
            if actual != source_counts or copied != source_counts:
                raise RuntimeError("Post-copy row-count verification failed; transaction rolled back")
            if destination.dialect.name == "postgresql":
                # Explicit IDs are copied; advance each generated integer PK sequence
                # so the next normal insert cannot collide with an imported ID.
                for table in TABLE_ORDER:
                    destination.execute(
                        text(
                            "SELECT setval(pg_get_serial_sequence(:table_name, 'id'), "
                            "COALESCE((SELECT MAX(id) FROM " + '"' + table + '"' + "), 1), "
                            "EXISTS (SELECT 1 FROM " + '"' + table + '"' + "))"
                        ),
                        {"table_name": table},
                    )
        return {"mode": "apply", "source_counts": source_counts,
                "copied_counts": copied, "destination_counts": copied,
                "backup_path": str(Path(backup_path).expanduser().resolve()),
                "copied": True}
    finally:
        if backup_engine is not None:
            backup_engine.dispose()
        source_engine.dispose()
        destination_engine.dispose()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, help="SQLite URL, e.g. sqlite:////path/db.sqlite3")
    parser.add_argument("--destination", required=True, help="PostgreSQL URL")
    parser.add_argument("--apply", action="store_true", help="Perform copy; default is dry-run")
    parser.add_argument("--backup", help="New backup file path; required with --apply")
    args = parser.parse_args()
    result = copy_database(args.source, args.destination, apply=args.apply, backup_path=args.backup)
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
