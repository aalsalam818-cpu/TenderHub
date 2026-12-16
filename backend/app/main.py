"""TenderHub API starter: owner bootstrap, login, role checks, and audit trail.

No public registration. Configure OWNER_EMAIL, OWNER_PASSWORD and JWT_SECRET
through deployment secrets before starting the service.
"""
from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Literal

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pwdlib import PasswordHash
from pydantic import BaseModel, EmailStr, Field

APP_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.getenv("DATABASE_PATH", str(APP_DIR.parent / "tenderhub.sqlite3")))
JWT_SECRET = os.getenv("JWT_SECRET", "")
JWT_ALGORITHM = "HS256"
TOKEN_MINUTES = int(os.getenv("TOKEN_MINUTES", "30"))
password_hash = PasswordHash.recommended()
bearer = HTTPBearer(auto_error=False)

StaffRole = Literal["administrator", "source_manager", "tender_reviewer", "support", "auditor"]
ROLE_PERMISSIONS = {
    "administrator": {"dashboard:read", "sources:manage", "tenders:review", "users:manage_limited", "audit:read"},
    "source_manager": {"dashboard:read", "sources:manage"},
    "tender_reviewer": {"dashboard:read", "tenders:review"},
    "support": {"dashboard:read", "diagnostics:read"},
    "auditor": {"dashboard:read", "audit:read"},
}

app = FastAPI(title="TenderHub API", version="0.1.0")


def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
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
        """)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def bootstrap_owner() -> None:
    email = os.getenv("OWNER_EMAIL", "").strip().lower()
    password = os.getenv("OWNER_PASSWORD", "")
    if not email and not password:
        return
    if not email or not password:
        raise RuntimeError("Set both OWNER_EMAIL and OWNER_PASSWORD, or neither.")
    if len(password) < 14:
        raise RuntimeError("OWNER_PASSWORD must be at least 14 characters.")
    with db_session() as db:
        existing = db.execute("SELECT id FROM users WHERE role='owner' LIMIT 1").fetchone()
        if existing:
            return
        db.execute(
            "INSERT INTO users(email,password_hash,role,active,created_at) VALUES(?,?, 'owner',1,?)",
            (email, password_hash.hash(password), utc_now()),
        )


@app.on_event("startup")
def startup() -> None:
    initialize_database()
    bootstrap_owner()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=256)


class StaffCreateRequest(BaseModel):
    email: EmailStr
    temporary_password: str = Field(min_length=14, max_length=256)
    role: StaffRole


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
    with db_session() as db:
        user = db.execute("SELECT id,email,role,active FROM users WHERE id=?", (user_id,)).fetchone()
    if not user or not user["active"]:
        raise HTTPException(status_code=401, detail="Account unavailable")
    return dict(user)


def require_owner(user=Depends(get_current_user)):
    if user["role"] != "owner":
        raise HTTPException(status_code=403, detail="Owner permission required")
    return user


def require_permission(permission: str):
    def dependency(user=Depends(get_current_user)):
        if user["role"] == "owner":
            return user
        if permission not in ROLE_PERMISSIONS.get(user["role"], set()):
            raise HTTPException(status_code=403, detail="Permission denied")
        return user
    return dependency


@app.get("/health")
def health():
    return {"status": "ok", "service": "TenderHub API"}


@app.post("/auth/login")
def login(body: LoginRequest):
    if not JWT_SECRET:
        raise HTTPException(status_code=503, detail="Authentication is not configured")
    with db_session() as db:
        user = db.execute(
            "SELECT id,email,password_hash,role,active FROM users WHERE email=? COLLATE NOCASE",
            (str(body.email),),
        ).fetchone()
    if not user or not user["active"] or not password_hash.verify(body.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Email or password is incorrect")
    now = datetime.now(timezone.utc)
    token = jwt.encode(
        {"sub": str(user["id"]), "iat": now, "exp": now + timedelta(minutes=TOKEN_MINUTES)},
        JWT_SECRET, algorithm=JWT_ALGORITHM,
    )
    with db_session() as db:
        db.execute(
            "INSERT INTO audit_log(actor_id,action,target,outcome,created_at) VALUES(?,?,?,?,?)",
            (user["id"], "auth.login", "session", "success", utc_now()),
        )
    return {"access_token": token, "token_type": "bearer", "expires_in": TOKEN_MINUTES * 60}


@app.get("/auth/me")
def me(user=Depends(get_current_user)):
    return {"id": user["id"], "email": user["email"], "role": user["role"]}


@app.post("/admin/staff", status_code=201)
def create_staff(body: StaffCreateRequest, owner=Depends(require_owner)):
    with db_session() as db:
        try:
            cursor = db.execute(
                "INSERT INTO users(email,password_hash,role,active,created_at) VALUES(?,?,?,?,?)",
                (str(body.email).lower(), password_hash.hash(body.temporary_password),
                 body.role, 1, utc_now()),
            )
        except sqlite3.IntegrityError:
            raise HTTPException(status_code=409, detail="This email already has an account")
        staff_id = cursor.lastrowid
        db.execute(
            "INSERT INTO audit_log(actor_id,action,target,outcome,created_at) VALUES(?,?,?,?,?)",
            (owner["id"], "staff.create", f"user:{staff_id}", "success", utc_now()),
        )
    return {"id": staff_id, "email": str(body.email).lower(), "role": body.role}


@app.get("/admin/audit")
def read_audit(limit: int = 100, user=Depends(require_permission("audit:read"))):
    limit = max(1, min(limit, 500))
    with db_session() as db:
        rows = db.execute(
            """SELECT audit_log.id, users.email AS actor_email, audit_log.action, audit_log.target, audit_log.outcome, audit_log.created_at
               FROM audit_log LEFT JOIN users ON users.id=audit_log.actor_id
               ORDER BY audit_log.id DESC LIMIT ?""", (limit,),
        ).fetchall()
    return [dict(row) for row in rows]


@app.get("/admin/overview")
def owner_overview(user=Depends(require_permission("dashboard:read"))):
    with db_session() as db:
        users = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        staff = db.execute("SELECT COUNT(*) FROM users WHERE role!='owner' AND active=1").fetchone()[0]
        events = db.execute("SELECT COUNT(*) FROM audit_log").fetchone()[0]
    return {"users": users, "active_staff": staff, "audit_events": events}
