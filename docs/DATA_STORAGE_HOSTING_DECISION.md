# TenderHub Data Storage and Free Hosting Decision

Status: evaluation only. No provider account has been created, no service has been connected, and nothing has been deployed.

## Requirements
- Keep the project at $0 upfront and do not enable paid services or billing.
- Do not store production records in a container's local filesystem.
- Keep credentials in deployment secret storage, never in Git.
- Keep the existing public tender feed and collection workflows unchanged while the API is prepared.
- Do not call the Owner console production-ready until backup and restore, authentication, session revocation, and deployed browser tests pass.

## Candidate preview architecture

### API hosting: Render Free Web Service
- Can run the FastAPI service from the Git repository and provide HTTPS.
- Free web services sleep after 15 minutes without inbound traffic and may take about a minute to wake.
- The local filesystem is ephemeral; SQLite files stored there can be lost on restart, sleep, or redeploy.
- Therefore, do not use the local SQLite database as persistent storage on this host.

Official limits: https://render.com/docs/free

### Database: Neon Free Postgres
- Provides a persistent managed PostgreSQL database suitable for a prototype.
- Free allowance currently lists 1 GB storage per project, 100 CU-hours per project, and 5 GB public network transfer per project per month.
- Free compute scales to zero after 5 minutes idle.
- Free plan has no scheduled backup schedules; it allows one manual snapshot and up to 6 hours of instant-restore history (within stated limits).
- Usage limits can suspend compute; monitor usage and do not assume unlimited free service.

Official plan details: https://neon.com/docs/introduction/plans

### Why not Render Free Postgres for retained project data
Render's current free-tier documentation says Free Postgres databases expire 30 days after creation. Do not use that as the project's long-term database.

Official limits: https://render.com/docs/free

## Important implementation work before connecting a hosted database
The current API uses Python's built-in SQLite driver directly (sqlite3), including SQLite-specific SQL and lastrowid. It cannot be pointed at a PostgreSQL connection string by changing an environment variable. A deliberate database-layer migration is required first, followed by tests against the selected PostgreSQL engine.

The current Docker image starts Uvicorn but does not configure a production database, persistent volume, migration runner, automated backups, or a deployed owner account.

## Safe next steps
1. Keep the existing PR #2 open and unmerged.
2. Build and test a database abstraction/migration to PostgreSQL on a separate branch or in this PR after review.
3. Add migration scripts and integration tests against PostgreSQL.
4. Add health checks that distinguish API availability from database readiness.
5. Add a documented backup/export and restore test before any real owner or tender data is entered.
6. Only after the code passes review, ask the Owner to approve creating/connecting free-tier accounts. Never enter card details or enable a paid plan without explicit approval.
7. Deploy a preview with test-only data first. Confirm cold starts, CORS, login, permissions, and database persistence across redeploys before considering any live use.

## Decision
Render Free + Neon Free is a possible $0 preview path, not a production guarantee. It is not activated. No claim is made that the Owner console is live or that a production database exists.