# TenderHub API — initial secure backend

This is the first backend foundation for the future Owner console. It is not yet connected to the public website or Android client.

## Included
- Owner account bootstrap from deployment environment variables.
- No public registration and no default credentials.
- Argon2 password hashing.
- Short-lived signed bearer tokens.
- Server-side Owner-only checks for staff creation, overview, and audit history.
- Basic append-only audit events through application routes.

## Run locally
Use Python 3.12 or newer.

```sh
cd backend
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
export OWNER_EMAIL='your-owner-email'
export OWNER_PASSWORD='use-a-long-unique-password'
export JWT_SECRET="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
uvicorn app.main:app --reload
```

Open the API documentation at `/docs` on the local server.

## Test
```sh
cd backend
pip install -r requirements.txt
pytest -q
```

## Important limits before production
- The default SQLite database is for development/small initial testing, not a production multi-instance deployment.
- Configure HTTPS, persistent encrypted backups, rate limiting, account recovery, MFA, session revocation, and a production database before public launch.
- Temporary staff passwords must be delivered through a secure process and changed on first login; that workflow is not implemented yet.
- The Owner is created only when both OWNER_EMAIL and OWNER_PASSWORD are configured. Existing Owner credentials are not silently overwritten.
- Keep all real secrets in deployment secret storage, never in Git.
