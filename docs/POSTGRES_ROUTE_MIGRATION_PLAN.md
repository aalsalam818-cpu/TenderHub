# PostgreSQL Route Migration Plan

## Current verified state

- The API in `backend/app/main.py` still opens SQLite connections directly with `sqlite3.connect`.
- The API initializes tables itself with SQLite-specific DDL and uses SQLite-only SQL details such as `PRAGMA`, `COLLATE NOCASE`, `?` parameters, and `.lastrowid`.
- `backend/app/db_config.py` creates SQLAlchemy engines for SQLite and PostgreSQL, but the API does not use it yet.
- SQLAlchemy models and the first Alembic migration describe the administrative tables. They are a schema foundation, not a completed runtime migration.
- CI for the PostgreSQL schema foundation completed successfully on commit `54337d03fcd56445af7cbc315eaec7e2db904e58137f0e0971666d70b5870eed`.

## Required implementation stages

### 1. Freeze and document the existing SQLite contract
- Keep the existing SQLite implementation working while the replacement is developed.
- Record the current columns, constraints, route response shapes, permission checks, and audit events.
- Preserve owner bootstrap behavior and lowercase email normalization.
- Do not change the default database or deployment configuration in this stage.

### 2. Add a database repository/session layer
- Introduce one database access layer used by routes and startup.
- Use SQLAlchemy Core/ORM statements and named parameters; do not emulate SQLite's `?` placeholders.
- Enable SQLite foreign-key enforcement on every SQLite connection.
- Ensure transaction rollback and connection cleanup on all exceptions.
- Keep HTTP response shapes and status codes unchanged.

### 3. Test both database engines
- Run the same authentication, owner bootstrap, staff, source, tender review, permission, and audit tests against SQLite and PostgreSQL.
- Use an isolated temporary PostgreSQL service in CI; never connect CI tests to a user's production database.
- Add tests for duplicate emails with different letter casing, duplicate source URLs, foreign keys, rollback, and generated IDs.
- Verify that Alembic migration output matches the SQLAlchemy model metadata.

### 4. Data migration tool (separate, explicit command)
- Require an explicit source SQLite path and destination PostgreSQL URL.
- Create and verify a timestamped SQLite backup before reading data.
- Copy tables in foreign-key-safe order: users, sources, audit_log, tender_review_queue.
- Preserve primary keys, password hashes, timestamps, owner identity, and audit history.
- Verify per-table row counts and key constraints after copying.
- Never delete or modify the source SQLite database.
- Refuse to overwrite a non-empty destination unless an explicit safe recovery procedure is implemented.

### 5. Cutover gates
- Do not switch runtime storage until all dual-engine tests and migration checks pass.
- Do not create a hosted database, configure billing, add payment details, deploy, or merge without the owner's explicit approval.
- Before any cutover, demonstrate a tested backup and restore procedure and a rollback path to the original SQLite database.

## Current blocker

The existing route layer is still SQLite-specific. Setting `DATABASE_URL` to PostgreSQL today would **not** switch the API safely. The next code change must introduce and test the repository/session layer before any production database connection is considered.
