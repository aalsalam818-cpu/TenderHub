"""TenderHub API starter: owner bootstrap, login, role checks, and audit trail.

No public registration. Configure OWNER_EMAIL, OWNER_PASSWORD and JWT_SECRET
through deployment secrets before starting the service.
"""
from __future__ import annotations

import hmac
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit
from typing import Literal

import jwt
from alembic import command
from alembic.config import Config
from sqlalchemy import func, select, text
from sqlalchemy.exc import IntegrityError

from app.db_config import create_database_engine
from app.db_session import create_session_factory, session_scope
from app.repositories import AuditLogRepository, SourceRepository, TenderReviewRepository, UserRepository
from app.models import AssistantIncident, AuditLog, Source, TenderReviewQueue, User
from fastapi import Depends, FastAPI, Header, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pwdlib import PasswordHash
from pydantic import BaseModel, EmailStr, Field

APP_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.getenv("DATABASE_PATH", str(APP_DIR.parent / "tenderhub.sqlite3")))
JWT_SECRET = os.getenv("JWT_SECRET", "")
APP_ENV = os.getenv("APP_ENV", "development").strip().lower()
JWT_ALGORITHM = "HS256"
TOKEN_MINUTES = int(os.getenv("TOKEN_MINUTES", "30"))
password_hash = PasswordHash.recommended()


def validate_auth_configuration() -> None:
    """Fail closed on weak signing keys or unsafe access-token lifetimes."""
    if APP_ENV in {"production", "prod"} and not JWT_SECRET:
        raise RuntimeError("JWT_SECRET must be configured in production.")
    if JWT_SECRET and len(JWT_SECRET.encode("utf-8")) < 32:
        raise RuntimeError("JWT_SECRET must contain at least 32 bytes.")
    if not 5 <= TOKEN_MINUTES <= 60:
        raise RuntimeError("TOKEN_MINUTES must be between 5 and 60.")
bearer = HTTPBearer(auto_error=False)

# Administrative and authentication routes use the explicitly configured SQLAlchemy engine.
# Setting DATABASE_URL selects PostgreSQL at startup, but this alone does not
# establish production readiness; backup/restore and cutover gates remain mandatory.
configured_database_url = os.getenv("DATABASE_URL", "").strip()
source_read_engine = create_database_engine(
    configured_database_url or f"sqlite:///{DB_PATH.as_posix()}"
)
source_read_sessions = create_session_factory(source_read_engine)


def serialize_source(source):
    return {
        "id": source.id,
        "name": source.name,
        "country": source.country,
        "url": source.url,
        "enabled": int(source.enabled),
        "reliability": source.reliability,
        "created_at": source.created_at,
        "updated_at": source.updated_at,
    }


def serialize_tender(tender):
    return {
        "id": tender.id,
        "source_id": tender.source_id,
        "title": tender.title,
        "country": tender.country,
        "source_url": tender.source_url,
        "published_at": tender.published_at,
        "review_status": tender.review_status,
        "reviewer_note": tender.reviewer_note,
        "created_at": tender.created_at,
        "updated_at": tender.updated_at,
    }

StaffRole = Literal["administrator", "source_manager", "tender_reviewer", "support", "auditor"]
ROLE_PERMISSIONS = {
    "administrator": {"dashboard:read", "sources:manage", "tenders:review", "users:manage_limited", "audit:read"},
    "source_manager": {"dashboard:read", "sources:manage"},
    "tender_reviewer": {"dashboard:read", "tenders:review"},
    "support": {"dashboard:read", "diagnostics:read"},
    "auditor": {"dashboard:read", "audit:read"},
}

app = FastAPI(title="TenderHub API", version="0.1.0")

# Only explicitly configured HTTPS front-end origins may call the API from browsers.
admin_web_origins = [
    origin.strip().rstrip("/")
    for origin in os.getenv("ADMIN_WEB_ORIGINS", "").split(",")
    if origin.strip()
]
if any(not origin.startswith("https://") for origin in admin_web_origins):
    raise RuntimeError("ADMIN_WEB_ORIGINS must contain explicit HTTPS origins only.")
if admin_web_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=admin_web_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
        allow_headers=["Authorization", "Content-Type"],
    )



def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    # SQLite enforces foreign keys per connection, not per database file.
    db.execute("PRAGMA foreign_keys = ON")
    return db


@contextmanager
def db_session():
    db = connect()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def initialize_database() -> None:
    if source_read_engine.dialect.name != "sqlite":
        raise RuntimeError("The legacy SQLite initializer cannot initialize a non-SQLite database.")
    with db_session() as db:
        db.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN
              ('owner','administrator','source_manager','tender_reviewer','support','auditor')),
            active INTEGER NOT NULL DEFAULT 1,
            must_change_password INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            actor_id INTEGER,
            action TEXT NOT NULL,
            target TEXT NOT NULL,
            outcome TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY(actor_id) REFERENCES users(id)
        );
        CREATE TABLE IF NOT EXISTS sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            country TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE,
            enabled INTEGER NOT NULL DEFAULT 1,
            reliability TEXT NOT NULL DEFAULT 'unverified'
                CHECK(reliability IN ('unverified','verified','degraded','blocked')),
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS tender_review_queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_id INTEGER,
            title TEXT NOT NULL,
            country TEXT NOT NULL,
            source_url TEXT NOT NULL,
            published_at TEXT,
            review_status TEXT NOT NULL DEFAULT 'pending'
                CHECK(review_status IN ('pending','approved','rejected','quarantined')),
            reviewer_note TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY(source_id) REFERENCES sources(id)
        );
        CREATE TABLE IF NOT EXISTS assistant_incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            severity TEXT NOT NULL CHECK(severity IN ('info','warning','critical')),
            status TEXT NOT NULL DEFAULT 'open'
                CHECK(status IN ('open','acknowledged','resolved')),
            title TEXT NOT NULL,
            summary TEXT NOT NULL,
            suggested_action TEXT NOT NULL DEFAULT '',
            approval_required INTEGER NOT NULL DEFAULT 1,
            created_by INTEGER,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY(created_by) REFERENCES users(id)
        );
        """)
        # Safe additive migration for databases created by earlier branch revisions.
        user_columns = {row[1] for row in db.execute("PRAGMA table_info(users)").fetchall()}
        if "must_change_password" not in user_columns:
            db.execute("ALTER TABLE users ADD COLUMN must_change_password INTEGER NOT NULL DEFAULT 0")
        if "token_version" not in user_columns:
            db.execute("ALTER TABLE users ADD COLUMN token_version INTEGER NOT NULL DEFAULT 0")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def validate_public_http_url(value: str) -> str:
    parsed = urlsplit(value.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.netloc or parsed.username or parsed.password:
        raise HTTPException(status_code=422, detail="A valid public HTTP or HTTPS URL is required")
    return value.strip()


def bootstrap_owner() -> None:
    email = os.getenv("OWNER_EMAIL", "").strip().lower()
    password = os.getenv("OWNER_PASSWORD", "")
    if not email and not password:
        return
    if not email or not password:
        raise RuntimeError("Set both OWNER_EMAIL and OWNER_PASSWORD, or neither.")
    if len(password) < 14:
        raise RuntimeError("OWNER_PASSWORD must be at least 14 characters.")
    with session_scope(source_read_sessions) as session:
        existing_owner = session.scalar(select(User.id).where(User.role == "owner").limit(1))
        if existing_owner is not None:
            return
        UserRepository(session).add(
            User(
                email=email,
                password_hash=password_hash.hash(password),
                role="owner",
                active=True,
                must_change_password=False,
                created_at=utc_now(),
            )
        )


def run_schema_migrations() -> None:
    """Apply additive Alembic migrations to the explicitly configured database."""
    config_path = APP_DIR.parent / "alembic.ini"
    config = Config(str(config_path))
    command.upgrade(config, "head")


@app.on_event("startup")
def startup() -> None:
    validate_auth_configuration()
    if source_read_engine.dialect.name == "sqlite":
        initialize_database()
    else:
        run_schema_migrations()
    bootstrap_owner()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=256)


class StaffCreateRequest(BaseModel):
    email: EmailStr
    temporary_password: str = Field(min_length=14, max_length=256)
    role: StaffRole


class StaffStatusRequest(BaseModel):
    active: bool


class PasswordChangeRequest(BaseModel):
    current_password: str = Field(min_length=1, max_length=256)
    new_password: str = Field(min_length=14, max_length=256)


def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer)):
    if credentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required")
    if not JWT_SECRET:
        raise HTTPException(status_code=503, detail="Authentication is not configured")
    try:
        payload = jwt.decode(credentials.credentials, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        user_id = int(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        raise HTTPException(status_code=401, detail="Invalid or expired session")
    with session_scope(source_read_sessions) as session:
        user = UserRepository(session).get_by_id(user_id)
        if user is None or not user.active:
            raise HTTPException(status_code=401, detail="Account unavailable")
        if payload.get("ver", 0) != int(user.token_version):
            raise HTTPException(status_code=401, detail="Session revoked; please sign in again")
        return {
            "id": user.id,
            "email": user.email,
            "role": user.role,
            "active": int(user.active),
            "must_change_password": int(user.must_change_password),
        }


def require_owner(user=Depends(get_current_user)):
    if user["must_change_password"]:
        raise HTTPException(status_code=403, detail="Change your temporary password before continuing")
    if user["role"] != "owner":
        raise HTTPException(status_code=403, detail="Owner permission required")
    return user


def require_permission(permission: str):
    def dependency(user=Depends(get_current_user)):
        if user["must_change_password"]:
            raise HTTPException(status_code=403, detail="Change your temporary password before continuing")
        if user["role"] == "owner":
            return user
        if permission not in ROLE_PERMISSIONS.get(user["role"], set()):
            raise HTTPException(status_code=403, detail="Permission denied")
        return user
    return dependency



class SourceCreateRequest(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    country: str = Field(min_length=2, max_length=100)
    url: str = Field(min_length=8, max_length=1000)
    enabled: bool = True


class SourceUpdateRequest(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=160)
    country: str | None = Field(default=None, min_length=2, max_length=100)
    url: str | None = Field(default=None, min_length=8, max_length=1000)
    enabled: bool | None = None
    reliability: Literal["unverified", "degraded", "blocked"] | None = None


class TenderQueueCreateRequest(BaseModel):
    source_id: int | None = None
    title: str = Field(min_length=3, max_length=500)
    country: str = Field(min_length=2, max_length=100)
    source_url: str = Field(min_length=8, max_length=1000)
    published_at: str | None = Field(default=None, max_length=40)


class TenderReviewRequest(BaseModel):
    review_status: Literal["approved", "rejected", "quarantined"]
    reviewer_note: str = Field(default="", max_length=2000)


class AssistantIncidentCreateRequest(BaseModel):
    severity: Literal["info", "warning", "critical"]
    title: str = Field(min_length=3, max_length=200)
    summary: str = Field(min_length=3, max_length=3000)
    suggested_action: str = Field(default="", max_length=3000)


class AssistantIncidentStatusRequest(BaseModel):
    status: Literal["acknowledged", "resolved"]


class MonitoringEventRequest(BaseModel):
    event: Literal["readiness_failed", "readiness_recovered"]
    run_id: int = Field(gt=0, le=2_147_483_647)


@app.get("/admin/sources")
def list_sources(user=Depends(require_permission("sources:manage"))):
    with session_scope(source_read_sessions) as session:
        rows = SourceRepository(session).list_all()
        return [serialize_source(row) for row in rows]


@app.post("/admin/sources", status_code=201)
def create_source(body: SourceCreateRequest, user=Depends(require_permission("sources:manage"))):
    now = utc_now()
    source_url = validate_public_http_url(body.url)
    try:
        with session_scope(source_read_sessions) as session:
            source = SourceRepository(session).add(
                Source(
                    name=body.name.strip(),
                    country=body.country.strip(),
                    url=source_url,
                    enabled=body.enabled,
                    reliability="unverified",
                    created_at=now,
                    updated_at=now,
                )
            )
            AuditLogRepository(session).add(
                AuditLog(
                    actor_id=user["id"],
                    action="source.create",
                    target=f"source:{source.id}",
                    outcome="success",
                    created_at=now,
                )
            )
            result = serialize_source(source)
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Source URL already exists")
    return result


@app.patch("/admin/sources/{source_id}")
def update_source(source_id: int, body: SourceUpdateRequest,
                  user=Depends(require_permission("sources:manage"))):
    changes = body.model_dump(exclude_unset=True, exclude_none=True)
    if not changes:
        raise HTTPException(status_code=400, detail="No source fields supplied")
    if "name" in changes:
        changes["name"] = changes["name"].strip()
    if "country" in changes:
        changes["country"] = changes["country"].strip()
    if "url" in changes:
        changes["url"] = validate_public_http_url(changes["url"])
    now = utc_now()
    changes["updated_at"] = now
    try:
        with session_scope(source_read_sessions) as session:
            repository = SourceRepository(session)
            source = repository.update_fields(source_id, changes)
            if source is None:
                raise HTTPException(status_code=404, detail="Source not found")
            AuditLogRepository(session).add(
                AuditLog(
                    actor_id=user["id"],
                    action="source.update",
                    target=f"source:{source_id}",
                    outcome="success",
                    created_at=now,
                )
            )
            result = serialize_source(source)
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Source URL already exists")
    return result


@app.get("/admin/tenders")
def list_tender_queue(review_status: Literal["pending", "approved", "rejected", "quarantined"] | None = None,
                      user=Depends(require_permission("tenders:review"))):
    with session_scope(source_read_sessions) as session:
        rows = TenderReviewRepository(session).list_all(review_status)
        return [serialize_tender(row) for row in rows]


@app.post("/admin/tenders/queue", status_code=201)
def queue_tender(body: TenderQueueCreateRequest,
                 user=Depends(require_permission("tenders:review"))):
    now = utc_now()
    tender_url = validate_public_http_url(body.source_url)
    try:
        with session_scope(source_read_sessions) as session:
            if body.source_id is not None and SourceRepository(session).get_by_id(body.source_id) is None:
                raise HTTPException(status_code=404, detail="Source not found")
            tender = TenderReviewRepository(session).add(
                TenderReviewQueue(
                    source_id=body.source_id,
                    title=body.title.strip(),
                    country=body.country.strip(),
                    source_url=tender_url,
                    published_at=body.published_at,
                    review_status="pending",
                    reviewer_note="",
                    created_at=now,
                    updated_at=now,
                )
            )
            AuditLogRepository(session).add(
                AuditLog(actor_id=user["id"], action="tender.queue",
                         target=f"tender:{tender.id}", outcome="success", created_at=now)
            )
            result = serialize_tender(tender)
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Tender could not be queued because a linked record is invalid")
    return result


@app.patch("/admin/tenders/{tender_id}/review")
def review_tender(tender_id: int, body: TenderReviewRequest,
                  user=Depends(require_permission("tenders:review"))):
    now = utc_now()
    with session_scope(source_read_sessions) as session:
        repository = TenderReviewRepository(session)
        tender = repository.review_pending(tender_id, body.review_status, body.reviewer_note.strip(), now)
        if tender is None:
            existing = session.get(__import__("app.models", fromlist=["TenderReviewQueue"]).TenderReviewQueue, tender_id)
            if existing is None:
                raise HTTPException(status_code=404, detail="Tender not found")
            raise HTTPException(status_code=409, detail="Only pending tenders can receive an initial review decision")
        AuditLogRepository(session).add(
            AuditLog(actor_id=user["id"], action=f"tender.{body.review_status}",
                     target=f"tender:{tender_id}", outcome="success", created_at=now)
        )
        return serialize_tender(tender)


@app.get("/admin/assistant/diagnostics")
def owner_assistant_diagnostics(owner=Depends(require_owner)):
    """Read-only first tool for the owner assistant; never changes production data."""
    try:
        with session_scope(source_read_sessions) as session:
            source_total = session.scalar(select(func.count()).select_from(Source)) or 0
            source_enabled = session.scalar(
                select(func.count()).select_from(Source).where(Source.enabled.is_(True))
            ) or 0
            source_reliability_rows = session.execute(
                select(Source.reliability, func.count()).group_by(Source.reliability)
            ).all()
            tender_total = session.scalar(select(func.count()).select_from(TenderReviewQueue)) or 0
            tender_pending = session.scalar(
                select(func.count()).select_from(TenderReviewQueue)
                .where(TenderReviewQueue.review_status == "pending")
            ) or 0
            tender_status_rows = session.execute(
                select(TenderReviewQueue.review_status, func.count())
                .group_by(TenderReviewQueue.review_status)
            ).all()
            database = {
                "engine": source_read_engine.dialect.name,
                "reachable": True,
            }
        return {
            "status": "ok",
            "mode": "read_only",
            "database": database,
            "sources": {
                "total": int(source_total),
                "enabled": int(source_enabled),
                "by_reliability": {str(name): int(count) for name, count in source_reliability_rows},
            },
            "tenders": {
                "total": int(tender_total),
                "pending_review": int(tender_pending),
                "by_status": {str(name): int(count) for name, count in tender_status_rows},
            },
            "checks": [
                {"name": "database_connection", "status": "ok"},
                {"name": "source_inventory", "status": "ok"},
                {"name": "tender_review_queue", "status": "ok"},
            ],
            "automation": {
                "monitoring_active": False,
                "automatic_repairs_active": False,
                "notifications_active": bool(os.getenv("MONITORING_WEBHOOK_SECRET", "").strip()),
            },
            "checked_at": utc_now(),
        }
    except Exception:
        # Do not leak connection strings, SQL, credentials, or internal exception details.
        raise HTTPException(status_code=503, detail="Diagnostics could not complete; check service logs")


def serialize_assistant_incident(incident):
    return {
        "id": incident.id,
        "severity": incident.severity,
        "status": incident.status,
        "title": incident.title,
        "summary": incident.summary,
        "suggested_action": incident.suggested_action,
        "approval_required": bool(incident.approval_required),
        "created_by": incident.created_by,
        "created_at": incident.created_at,
        "updated_at": incident.updated_at,
        "execution_performed": False,
    }


@app.get("/admin/assistant/incidents")
def list_assistant_incidents(limit: int = 50, owner=Depends(require_owner)):
    if limit < 1 or limit > 200:
        raise HTTPException(status_code=422, detail="Limit must be between 1 and 200")
    with session_scope(source_read_sessions) as session:
        rows = session.scalars(
            select(AssistantIncident).order_by(AssistantIncident.id.desc()).limit(limit)
        ).all()
        return [serialize_assistant_incident(row) for row in rows]


@app.post("/admin/assistant/incidents", status_code=201)
def create_assistant_incident(body: AssistantIncidentCreateRequest, owner=Depends(require_owner)):
    now = utc_now()
    with session_scope(source_read_sessions) as session:
        incident = AssistantIncident(
            severity=body.severity,
            status="open",
            title=body.title,
            summary=body.summary,
            suggested_action=body.suggested_action,
            approval_required=True,
            created_by=owner["id"],
            created_at=now,
            updated_at=now,
        )
        session.add(incident)
        session.flush()
        AuditLogRepository(session).add(
            AuditLog(
                actor_id=owner["id"],
                action="assistant.incident.create",
                target=f"assistant_incident:{incident.id}",
                outcome="success",
                created_at=now,
            )
        )
        return serialize_assistant_incident(incident)


@app.patch("/admin/assistant/incidents/{incident_id}")
def update_assistant_incident_status(
    incident_id: int,
    body: AssistantIncidentStatusRequest,
    owner=Depends(require_owner),
):
    now = utc_now()
    with session_scope(source_read_sessions) as session:
        incident = session.get(AssistantIncident, incident_id)
        if incident is None:
            raise HTTPException(status_code=404, detail="Incident not found")
        if incident.status == "resolved":
            raise HTTPException(status_code=409, detail="Resolved incidents are immutable")
        incident.status = body.status
        incident.updated_at = now
        AuditLogRepository(session).add(
            AuditLog(
                actor_id=owner["id"],
                action=f"assistant.incident.{body.status}",
                target=f"assistant_incident:{incident.id}",
                outcome="success",
                created_at=now,
            )
        )
        return serialize_assistant_incident(incident)


@app.post("/internal/monitoring/events")
def receive_monitoring_event(
    body: MonitoringEventRequest,
    x_monitoring_secret: str | None = Header(default=None),
):
    """Accept only authenticated, fixed-schema readiness events from the monitor."""
    configured_secret = os.getenv("MONITORING_WEBHOOK_SECRET", "").strip()
    if len(configured_secret.encode("utf-8")) < 32:
        raise HTTPException(status_code=503, detail="Monitoring event receiver is not configured")
    if not x_monitoring_secret or not hmac.compare_digest(x_monitoring_secret, configured_secret):
        raise HTTPException(status_code=401, detail="Invalid monitoring credentials")

    incident_title = "فشل فحص جاهزية TenderHub"
    now = utc_now()
    with session_scope(source_read_sessions) as session:
        incident = session.scalar(
            select(AssistantIncident)
            .where(
                AssistantIncident.title == incident_title,
                AssistantIncident.status.in_(("open", "acknowledged")),
            )
            .order_by(AssistantIncident.id.desc())
            .limit(1)
        )
        if body.event == "readiness_failed":
            if incident is None:
                incident = AssistantIncident(
                    severity="critical",
                    status="open",
                    title=incident_title,
                    summary="فشل فحص جاهزية الخادم أو اتصال قاعدة البيانات. راجع تقرير المراقبة.",
                    suggested_action="افحص سجلات الخادم وقاعدة البيانات وحدد السبب قبل أي إصلاح. لا تنفذ تغييرات دون موافقة المالك.",
                    approval_required=True,
                    created_by=None,
                    created_at=now,
                    updated_at=now,
                )
                session.add(incident)
                session.flush()
                action = "monitoring.readiness_failed"
            else:
                incident.severity = "critical"
                incident.summary = "ما زال فحص جاهزية الخادم أو اتصال قاعدة البيانات يفشل. راجع أحدث تقرير مراقبة."
                incident.updated_at = now
                action = None
            if action:
                AuditLogRepository(session).add(
                    AuditLog(actor_id=None, action=action, target=f"assistant_incident:{incident.id}",
                             outcome="success", created_at=now)
                )
            return {"status": "recorded", "incident": serialize_assistant_incident(incident)}

        if incident is None:
            return {"status": "no_open_incident", "incident": None}

        incident.status = "resolved"
        incident.updated_at = now
        recovery = AssistantIncident(
            severity="info",
            status="open",
            title="عاد فحص جاهزية TenderHub سليماً",
            summary="عاد فحص /ready بنجاح بعد تسجيل عطل سابق. هذا يؤكد اتصال قاعدة البيانات فقط.",
            suggested_action="لا يلزم إجراء تلقائي؛ راجع سجل الحادث السابق عند الحاجة.",
            approval_required=True,
            created_by=None,
            created_at=now,
            updated_at=now,
        )
        session.add(recovery)
        session.flush()
        AuditLogRepository(session).add(
            AuditLog(actor_id=None, action="monitoring.readiness_recovered",
                     target=f"assistant_incident:{recovery.id}", outcome="success", created_at=now)
        )
        return {"status": "recovered", "incident": serialize_assistant_incident(recovery)}


@app.get("/ready")
def readiness():
    """Verify the API process and its configured database can answer a lightweight query."""
    try:
        with source_read_engine.connect() as connection:
            result = connection.execute(text("SELECT 1")).scalar_one()
        if result != 1:
            raise RuntimeError("Database readiness query returned an unexpected result")
        if not JWT_SECRET:
            raise RuntimeError("Authentication is not configured")
        return {"status": "ready", "checks": {"database": "ok", "authentication": "configured"}}
    except Exception:
        # Keep connection details and driver errors out of the public health response.
        raise HTTPException(status_code=503, detail="Service is not ready")


@app.get("/health")
def health():
    return {"status": "ok", "service": "TenderHub API"}


@app.post("/auth/login")
def login(body: LoginRequest):
    if not JWT_SECRET:
        raise HTTPException(status_code=503, detail="Authentication is not configured")
    now = datetime.now(timezone.utc)
    with session_scope(source_read_sessions) as session:
        user = UserRepository(session).get_by_email(str(body.email))
        if user is None or not user.active or not password_hash.verify(body.password, user.password_hash):
            raise HTTPException(status_code=401, detail="Email or password is incorrect")
        token = jwt.encode(
            {"sub": str(user.id), "ver": int(user.token_version), "iat": now, "exp": now + timedelta(minutes=TOKEN_MINUTES)},
            JWT_SECRET, algorithm=JWT_ALGORITHM,
        )
        AuditLogRepository(session).add(
            AuditLog(actor_id=user.id, action="auth.login", target="session",
                     outcome="success", created_at=utc_now())
        )
        must_change_password = bool(user.must_change_password)
    return {
        "access_token": token, "token_type": "bearer", "expires_in": TOKEN_MINUTES * 60,
        "must_change_password": must_change_password,
    }


@app.get("/auth/me")
def me(user=Depends(get_current_user)):
    return {
        "id": user["id"], "email": user["email"], "role": user["role"],
        "must_change_password": bool(user["must_change_password"]),
    }


@app.post("/auth/change-password")
def change_password(body: PasswordChangeRequest, user=Depends(get_current_user)):
    if body.current_password == body.new_password:
        raise HTTPException(status_code=422, detail="New password must be different")
    with session_scope(source_read_sessions) as session:
        account = UserRepository(session).get_by_id(user["id"])
        if account is None or not password_hash.verify(body.current_password, account.password_hash):
            raise HTTPException(status_code=401, detail="Current password is incorrect")
        account.password_hash = password_hash.hash(body.new_password)
        account.must_change_password = False
        account.token_version += 1
        AuditLogRepository(session).add(
            AuditLog(actor_id=account.id, action="auth.password_change", target="account",
                     outcome="success", created_at=utc_now())
        )
    return {"status": "password_changed", "must_change_password": False}


@app.get("/admin/staff")
def list_staff(owner=Depends(require_owner)):
    with session_scope(source_read_sessions) as session:
        rows = session.scalars(
            select(User).where(User.role != "owner").order_by(User.id.desc())
        ).all()
        return [
            {"id": row.id, "email": row.email, "role": row.role,
             "active": bool(row.active), "created_at": row.created_at}
            for row in rows
        ]


@app.post("/admin/staff", status_code=201)
def create_staff(body: StaffCreateRequest, owner=Depends(require_owner)):
    email = str(body.email).strip().lower()
    now = utc_now()
    try:
        with session_scope(source_read_sessions) as session:
            staff = UserRepository(session).add(
                User(
                    email=email,
                    password_hash=password_hash.hash(body.temporary_password),
                    role=body.role,
                    active=True,
                    must_change_password=True,
                    created_at=now,
                )
            )
            AuditLogRepository(session).add(
                AuditLog(actor_id=owner["id"], action="staff.create",
                         target=f"user:{staff.id}", outcome="success", created_at=now)
            )
            result = {"id": staff.id, "email": staff.email, "role": staff.role}
    except IntegrityError:
        raise HTTPException(status_code=409, detail="This email already has an account")
    return result


@app.patch("/admin/staff/{staff_id}/status")
def update_staff_status(staff_id: int, body: StaffStatusRequest,
                        owner=Depends(require_owner)):
    if staff_id == owner["id"]:
        raise HTTPException(status_code=400, detail="You cannot change your own account status")
    now = utc_now()
    with session_scope(source_read_sessions) as session:
        staff = UserRepository(session).get_by_id(staff_id)
        if staff is None:
            raise HTTPException(status_code=404, detail="Staff account not found")
        if staff.role == "owner":
            raise HTTPException(status_code=403, detail="Owner accounts cannot be changed here")
        if bool(staff.active) != body.active:
            staff.active = body.active
            staff.token_version += 1
            AuditLogRepository(session).add(
                AuditLog(
                    actor_id=owner["id"],
                    action="staff.enable" if body.active else "staff.disable",
                    target=f"user:{staff_id}",
                    outcome="success",
                    created_at=now,
                )
            )
        result = {
            "id": staff.id, "email": staff.email, "role": staff.role,
            "active": bool(staff.active), "created_at": staff.created_at,
        }
    return result


@app.get("/admin/audit")
def read_audit(limit: int = 100, user=Depends(require_permission("audit:read"))):
    limit = max(1, min(limit, 500))
    with session_scope(source_read_sessions) as session:
        return AuditLogRepository(session).list_with_actor(limit)


@app.get("/admin/overview")
def owner_overview(user=Depends(require_permission("dashboard:read"))):
    with session_scope(source_read_sessions) as session:
        users, staff = UserRepository(session).counts()
        events = session.scalar(select(func.count()).select_from(AuditLog)) or 0
    return {"users": users, "active_staff": staff, "audit_events": int(events)}
