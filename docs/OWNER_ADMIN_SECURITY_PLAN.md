# Owner and Administration Foundation

Status: design baseline only. This document does not claim that authentication, a database, or server-enforced permissions are implemented.

## Product identity
- Keep the internal repository name TenderHub for now.
- Keep the public product name, logo, domain, and email configurable and undecided.
- Do not hard-code the temporary display name "Forsado" into new backend or app modules.

## Account model
- Exactly one initial Owner account, provisioned through a secure deployment-time process.
- Never create a default username/password or expose owner registration publicly.
- Owner account requires verified email and strong authentication; add MFA when the selected identity provider supports it.
- Staff accounts are invited by the Owner; no public staff registration.
- Sessions must be revocable. Passwords and tokens must never be stored in source control or browser localStorage.

## Role model
- Owner: full control, including roles, sources, tenders, users, settings, audit logs, backups, and security.
- Administrator: only the modules explicitly granted by Owner; cannot grant Owner access, transfer ownership, or disable the Owner.
- Source Manager: manage source configuration and run source checks only when granted.
- Tender Reviewer: review/approve/quarantine tender records only when granted.
- Support: view limited operational diagnostics; no access to private user data or secrets unless separately granted.
- Read-only Auditor: view permitted reports and immutable audit history; no mutations.

## Permission rules
- Enforce permissions on the server/API for every protected operation; hiding buttons in the UI is not security.
- Deny by default. A missing permission means access is denied.
- Owner-only actions: create/revoke administrators, grant/revoke permissions, change security settings, export sensitive data, restore backups, transfer ownership, and permanently delete data.
- Destructive actions require a clear confirmation and an audit event. Prefer reversible archive/quarantine over deletion.
- Staff must never read passwords, authentication secrets, or other users' private account data.
- Record actor, action, target, timestamp, outcome, and relevant before/after metadata in an append-only audit trail. Never log passwords, tokens, or secret values.

## Core admin areas
1. Overview: source health, last successful data update, workflow status, errors.
2. Sources: enable/disable, configuration, test history, reliability state.
3. Tenders: review, duplicate/conflict queue, archive/quarantine, source link.
4. Users and staff: invite, suspend, role and permission assignment.
5. Security: sessions, MFA status, access history, recovery procedures.
6. Backups: backup status, restore-test evidence, owner approval for restore.
7. Branding: editable product name, logo, language, domain and support contact; no brand name fixed yet.
8. Audit: searchable history of administrative actions.

## Architecture decision gates
- Keep the existing static tender feed and scheduled collection workflows working while the app is built.
- A real Owner console requires a backend API, persistent database, identity/authentication, server-side authorization, and audit logging. GitHub Pages/localStorage alone cannot provide these guarantees.
- Evaluate a free-tier-capable backend and hosting path before choosing providers. Do not enable paid services, buy a domain, configure paid email, or incur usage charges without explicit Owner approval.
- Keep credentials in deployment secrets, never in Git files.
- Android app, public website, and Owner console must use the same authenticated API for protected data/actions.

## Acceptance criteria before calling the Owner console ready
- Unauthenticated visitors cannot access protected admin data or APIs.
- Staff permissions are checked server-side and tested for allowed and denied cases.
- Only the Owner can grant privileged roles or perform Owner-only actions.
- A staff member cannot elevate their own role or access another user's private data.
- Audit events are created for all privileged actions and cannot be edited through the app.
- Session revocation and account recovery are tested.
- Backup restore is tested before production use.
- No real credentials or secrets are committed to the repository.

## Current implementation status
- Existing `index.html` includes a browser-local demo control panel. It is not a secure admin system.
- Existing tender data and source update workflows remain separate from this future authenticated admin backend.
- This document is a specification baseline, not a deployed feature.
