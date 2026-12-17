# TenderHub API — initial secure backend

This branch includes an initial Arabic Owner web console at `/admin.html` plus the API foundation. It is not deployed and is not yet connected to the public tender feed or Android client.

## Included
- Owner account bootstrap from deployment environment variables.
- No public registration and no default credentials.
- Argon2 password hashing.
- Short-lived signed bearer tokens.
- Staff accounts created with temporary passwords must change them at first login; protected administration routes remain blocked until the change succeeds.
- Server-side Owner-only checks for staff creation, overview, and audit history.
- Basic append-only audit events through application routes.
- Source registry and tender review queue APIs with role checks.
- Tender review decisions are one-time: only records still marked `pending` can be approved, rejected, or quarantined; a second decision is rejected with HTTP 409.
- Arabic responsive admin page for login, source controls, tender review, audit view, and Owner-only staff creation.
- Browser access is disabled unless exact HTTPS origins are configured in `ADMIN_WEB_ORIGINS`.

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
# Set only after deploying the admin page to its final HTTPS origin.
export ADMIN_WEB_ORIGINS='https://your-admin-site.example'
uvicorn app.main:app --reload
```

Open the API documentation at `/docs` on the local server. The static admin page is at the repository root as `admin.html`; host it over HTTPS and set `ADMIN_WEB_ORIGINS` to its exact origin (scheme + host, no path). Do not use `*`.

## Test
```sh
cd backend
pip install -r requirements.txt
pytest -q
```

## Important limits before production
- The default SQLite database is for development/small initial testing, not a production multi-instance deployment.
- Configure HTTPS, persistent encrypted backups, rate limiting, account recovery, MFA, session revocation, and a production database before public launch.
- The admin page is a first UI pass and has not been browser-tested against a deployed API.
- Temporary staff passwords must be delivered through a secure process. The API and Arabic admin page now enforce a password change at first login before staff can use protected administration routes.
- The Owner is created only when both OWNER_EMAIL and OWNER_PASSWORD are configured. Existing Owner credentials are not silently overwritten.
- Keep all real secrets in deployment secret storage, never in Git.
