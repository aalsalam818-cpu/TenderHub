import importlib

import pytest
from fastapi.testclient import TestClient


def make_client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "test.sqlite3"))
    monkeypatch.setenv("JWT_SECRET", "test-only-secret-that-is-long-enough")
    monkeypatch.setenv("OWNER_EMAIL", "owner@example.com")
    monkeypatch.setenv("OWNER_PASSWORD", "a-long-test-owner-password")
    from app import main
    importlib.reload(main)
    main.initialize_database()
    main.bootstrap_owner()
    return main, TestClient(main.app)


def login_headers(client, email, password):
    response = client.post("/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200
    data = response.json()
    headers = {"Authorization": f"Bearer {data['access_token']}"}
    if data.get("must_change_password"):
        changed = client.post("/auth/change-password", headers=headers, json={
            "current_password": password,
            "new_password": "a-long-permanent-staff-password",
        })
        assert changed.status_code == 200
        password = "a-long-permanent-staff-password"
        refreshed = client.post("/auth/login", json={"email": email, "password": password})
        assert refreshed.status_code == 200
        headers = {"Authorization": "Bearer " + refreshed.json()["access_token"]}
    return headers


def create_staff(client, owner_headers, email, role):
    return client.post("/admin/staff", headers=owner_headers, json={
        "email": email,
        "temporary_password": "a-long-temporary-password",
        "role": role,
    })


def test_staff_must_change_temporary_password_before_admin_access(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    created = create_staff(client, owner_headers, "newstaff@example.com", "source_manager")
    assert created.status_code == 201

    login = client.post("/auth/login", json={
        "email": "newstaff@example.com",
        "password": "a-long-temporary-password",
    })
    assert login.status_code == 200
    assert login.json()["must_change_password"] is True
    headers = {"Authorization": f"Bearer {login.json()['access_token']}"}
    me = client.get("/auth/me", headers=headers)
    assert me.status_code == 200
    assert me.json()["must_change_password"] is True
    assert client.get("/admin/sources", headers=headers).status_code == 403

    wrong_current = client.post("/auth/change-password", headers=headers, json={
        "current_password": "not-the-temporary-password",
        "new_password": "a-long-permanent-staff-password",
    })
    assert wrong_current.status_code == 401

    same_password = client.post("/auth/change-password", headers=headers, json={
        "current_password": "a-long-temporary-password",
        "new_password": "a-long-temporary-password",
    })
    assert same_password.status_code == 422

    changed = client.post("/auth/change-password", headers=headers, json={
        "current_password": "a-long-temporary-password",
        "new_password": "a-long-permanent-staff-password",
    })
    assert changed.status_code == 200
    assert changed.json()["must_change_password"] is False
    assert client.get("/auth/me", headers=headers).status_code == 401
    assert client.get("/admin/sources", headers=headers).status_code == 401

    assert client.post("/auth/login", json={
        "email": "newstaff@example.com",
        "password": "a-long-temporary-password",
    }).status_code == 401
    new_login = client.post("/auth/login", json={
        "email": "newstaff@example.com",
        "password": "a-long-permanent-staff-password",
    })
    assert new_login.status_code == 200
    assert new_login.json()["must_change_password"] is False
    fresh_headers = {"Authorization": "Bearer " + new_login.json()["access_token"]}
    assert client.get("/auth/me", headers=fresh_headers).status_code == 200
    assert client.get("/admin/sources", headers=fresh_headers).status_code == 200


def test_owner_and_staff_permissions_are_enforced(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    assert client.get("/admin/overview", headers=owner_headers).status_code == 200
    assert client.get("/admin/audit", headers=owner_headers).status_code == 200

    assert create_staff(client, owner_headers, "reviewer@example.com", "tender_reviewer").status_code == 201
    assert create_staff(client, owner_headers, "auditor@example.com", "auditor").status_code == 201

    reviewer_headers = login_headers(client, "reviewer@example.com", "a-long-temporary-password")
    assert client.get("/admin/overview", headers=reviewer_headers).status_code == 200
    assert client.get("/admin/audit", headers=reviewer_headers).status_code == 403
    assert client.post("/admin/staff", headers=reviewer_headers, json={
        "email": "other@example.com",
        "temporary_password": "another-long-temporary-password",
        "role": "support",
    }).status_code == 403

    auditor_headers = login_headers(client, "auditor@example.com", "a-long-temporary-password")
    assert client.get("/admin/audit", headers=auditor_headers).status_code == 200
    assert client.post("/admin/staff", headers=auditor_headers, json={
        "email": "another@example.com",
        "temporary_password": "another-long-temporary-password",
        "role": "support",
    }).status_code == 403


def test_protected_routes_reject_anonymous_users(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    assert client.get("/admin/overview").status_code == 401
    assert client.get("/admin/audit").status_code == 401



def test_source_manager_can_manage_sources_but_not_tenders(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    assert create_staff(client, owner_headers, "sources@example.com", "source_manager").status_code == 201
    headers = login_headers(client, "sources@example.com", "a-long-temporary-password")

    created = client.post("/admin/sources", headers=headers, json={
        "name": "Jordan public tenders",
        "country": "Jordan",
        "url": "https://example.gov.jo/tenders",
    })
    assert created.status_code == 201
    source_id = created.json()["id"]
    assert created.json()["reliability"] == "unverified"
    assert client.get("/admin/sources", headers=headers).status_code == 200
    changed = client.patch(f"/admin/sources/{source_id}", headers=headers, json={
        "enabled": False,
        "reliability": "degraded",
    })
    assert changed.status_code == 200
    assert changed.json()["enabled"] == 0
    assert changed.json()["reliability"] == "degraded"
    assert client.get("/admin/tenders", headers=headers).status_code == 403


def test_tender_reviewer_can_review_but_not_manage_sources(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    assert create_staff(client, owner_headers, "reviewer2@example.com", "tender_reviewer").status_code == 201
    headers = login_headers(client, "reviewer2@example.com", "a-long-temporary-password")

    queued = client.post("/admin/tenders/queue", headers=headers, json={
        "title": "Office furniture supply",
        "country": "United Arab Emirates",
        "source_url": "https://example.gov.ae/tender/123",
    })
    assert queued.status_code == 201
    tender_id = queued.json()["id"]
    assert queued.json()["review_status"] == "pending"
    reviewed = client.patch(f"/admin/tenders/{tender_id}/review", headers=headers, json={
        "review_status": "approved",
        "reviewer_note": "Checked against the source notice",
    })
    assert reviewed.status_code == 200
    assert reviewed.json()["review_status"] == "approved"

    # A decided tender cannot be silently changed by a later review request.
    repeated = client.patch(f"/admin/tenders/{tender_id}/review", headers=headers, json={
        "review_status": "rejected",
        "reviewer_note": "Attempt to overwrite an approved decision",
    })
    assert repeated.status_code == 409
    current = client.get("/admin/tenders?review_status=approved", headers=headers).json()
    assert len(current) == 1
    assert current[0]["id"] == tender_id
    assert current[0]["review_status"] == "approved"
    assert client.get("/admin/sources", headers=headers).status_code == 403


def test_owner_can_access_source_and_tender_admin_routes(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    assert client.get("/admin/sources", headers=owner_headers).status_code == 200
    assert client.get("/admin/tenders", headers=owner_headers).status_code == 200
    assert client.post("/admin/sources", headers=owner_headers, json={
        "name": "Test source",
        "country": "Testland",
        "url": "https://example.test/tenders",
    }).status_code == 201



def test_source_urls_must_be_http_and_reliability_cannot_be_self_certified(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    assert create_staff(client, owner_headers, "sources2@example.com", "source_manager").status_code == 201
    headers = login_headers(client, "sources2@example.com", "a-long-temporary-password")

    invalid = client.post("/admin/sources", headers=headers, json={
        "name": "Invalid source",
        "country": "Testland",
        "url": "javascript:alert(1)",
    })
    assert invalid.status_code == 422

    created = client.post("/admin/sources", headers=headers, json={
        "name": "Valid source",
        "country": "Testland",
        "url": "https://example.test/tenders",
    })
    assert created.status_code == 201
    source_id = created.json()["id"]
    forged = client.patch(f"/admin/sources/{source_id}", headers=headers, json={
        "reliability": "verified",
    })
    assert forged.status_code == 422


def test_tender_queue_rejects_non_http_source_links(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    response = client.post("/admin/tenders/queue", headers=owner_headers, json={
        "title": "Suspicious link tender",
        "country": "Testland",
        "source_url": "file:///etc/passwd",
    })
    assert response.status_code == 422



def test_source_and_tender_actions_are_written_to_audit_log(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")

    source = client.post("/admin/sources", headers=owner_headers, json={
        "name": "Audit test source",
        "country": "Testland",
        "url": "https://audit.example.test/tenders",
    })
    assert source.status_code == 201
    source_id = source.json()["id"]

    tender = client.post("/admin/tenders/queue", headers=owner_headers, json={
        "source_id": source_id,
        "title": "Audit test tender",
        "country": "Testland",
        "source_url": "https://audit.example.test/tenders/1",
    })
    assert tender.status_code == 201
    tender_id = tender.json()["id"]

    reviewed = client.patch(f"/admin/tenders/{tender_id}/review", headers=owner_headers, json={
        "review_status": "quarantined",
        "reviewer_note": "Needs source confirmation",
    })
    assert reviewed.status_code == 200

    events = client.get("/admin/audit", headers=owner_headers).json()
    actions = [event["action"] for event in events]
    assert "source.create" in actions
    assert "tender.queue" in actions
    assert "tender.quarantined" in actions


def test_duplicate_source_url_is_rejected(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    payload = {
        "name": "First source",
        "country": "Testland",
        "url": "https://duplicate.example.test/tenders",
    }
    assert client.post("/admin/sources", headers=owner_headers, json=payload).status_code == 201
    payload["name"] = "Duplicate source"
    duplicate = client.post("/admin/sources", headers=owner_headers, json=payload)
    assert duplicate.status_code == 409



def test_admin_cors_requires_explicit_https_origin(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "cors.sqlite3"))
    monkeypatch.setenv("JWT_SECRET", "test-only-secret-that-is-long-enough")
    monkeypatch.setenv("OWNER_EMAIL", "owner@example.com")
    monkeypatch.setenv("OWNER_PASSWORD", "a-long-test-owner-password")
    monkeypatch.setenv("ADMIN_WEB_ORIGINS", "https://admin.example.com")
    from app import main
    importlib.reload(main)
    client = TestClient(main.app)

    allowed = client.options("/auth/login", headers={
        "Origin": "https://admin.example.com",
        "Access-Control-Request-Method": "POST",
        "Access-Control-Request-Headers": "authorization,content-type",
    })
    assert allowed.headers.get("access-control-allow-origin") == "https://admin.example.com"

    denied = client.options("/auth/login", headers={
        "Origin": "https://evil.example",
        "Access-Control-Request-Method": "POST",
    })
    assert "access-control-allow-origin" not in denied.headers



def test_sqlite_foreign_keys_are_enabled_on_every_connection(tmp_path, monkeypatch):
    main, _ = make_client(tmp_path, monkeypatch)

    with main.db_session() as db:
        assert db.execute("PRAGMA foreign_keys").fetchone()[0] == 1
        try:
            db.execute(
                "INSERT INTO audit_log(actor_id,action,target,outcome,created_at) VALUES(?,?,?,?,?)",
                (999999, "test.invalid_actor", "test", "success", main.utc_now()),
            )
        except Exception as exc:
            import sqlite3
            assert isinstance(exc, sqlite3.IntegrityError)
        else:
            raise AssertionError("SQLite accepted an audit row with a missing user")


def test_source_list_orm_route_preserves_legacy_response_shape(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    created = client.post("/admin/sources", headers=owner_headers, json={
        "name": "Legacy shape source",
        "country": "Testland",
        "url": "https://shape.example.test/tenders",
        "enabled": False,
    })
    assert created.status_code == 201
    listed = client.get("/admin/sources", headers=owner_headers)
    assert listed.status_code == 200
    assert listed.json() == [{
        "id": created.json()["id"],
        "name": "Legacy shape source",
        "country": "Testland",
        "url": "https://shape.example.test/tenders",
        "enabled": 0,
        "reliability": "unverified",
        "created_at": created.json()["created_at"],
        "updated_at": created.json()["updated_at"],
    }]


def test_source_update_rejects_duplicate_url_and_missing_source(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    first = client.post("/admin/sources", headers=owner_headers, json={
        "name": "First source",
        "country": "Testland",
        "url": "https://first.example.test/tenders",
    })
    second = client.post("/admin/sources", headers=owner_headers, json={
        "name": "Second source",
        "country": "Testland",
        "url": "https://second.example.test/tenders",
    })
    assert first.status_code == 201 and second.status_code == 201

    duplicate = client.patch(
        f"/admin/sources/{second.json()['id']}",
        headers=owner_headers,
        json={"url": "https://first.example.test/tenders"},
    )
    assert duplicate.status_code == 409
    missing = client.patch(
        "/admin/sources/999999",
        headers=owner_headers,
        json={"name": "Missing source"},
    )
    assert missing.status_code == 404


def test_login_email_lookup_is_case_insensitive_and_audited(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    response = client.post("/auth/login", json={
        "email": "OWNER@EXAMPLE.COM",
        "password": "a-long-test-owner-password",
    })
    assert response.status_code == 200
    headers = {"Authorization": f"Bearer {response.json()['access_token']}"}
    assert client.get("/auth/me", headers=headers).json()["email"] == "owner@example.com"
    actions = [event["action"] for event in client.get("/admin/audit", headers=headers).json()]
    assert "auth.login" in actions


def test_owner_bootstrap_requires_both_secrets_and_does_not_replace_existing_owner(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "bootstrap.sqlite3"))
    monkeypatch.setenv("JWT_SECRET", "test-only-secret-that-is-long-enough")
    monkeypatch.delenv("OWNER_EMAIL", raising=False)
    monkeypatch.delenv("OWNER_PASSWORD", raising=False)
    from app import main
    importlib.reload(main)
    main.initialize_database()
    main.bootstrap_owner()
    with main.db_session() as db:
        assert db.execute("SELECT COUNT(*) FROM users WHERE role='owner'").fetchone()[0] == 0

    monkeypatch.setenv("OWNER_EMAIL", "owner@example.com")
    monkeypatch.setenv("OWNER_PASSWORD", "a-long-test-owner-password")
    main.bootstrap_owner()
    main.bootstrap_owner()
    with main.db_session() as db:
        rows = db.execute("SELECT email,role FROM users WHERE role='owner'").fetchall()
        assert len(rows) == 1
        assert rows[0]["email"] == "owner@example.com"



def test_production_requires_jwt_secret(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "production-auth.sqlite3"))
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("JWT_SECRET", raising=False)
    monkeypatch.delenv("OWNER_EMAIL", raising=False)
    monkeypatch.delenv("OWNER_PASSWORD", raising=False)
    from app import main
    importlib.reload(main)

    with pytest.raises(RuntimeError, match="JWT_SECRET must be configured in production"):
        main.validate_auth_configuration()


def test_weak_jwt_signing_secret_is_rejected(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "weak-secret.sqlite3"))
    monkeypatch.setenv("JWT_SECRET", "too-short-secret")
    monkeypatch.delenv("OWNER_EMAIL", raising=False)
    monkeypatch.delenv("OWNER_PASSWORD", raising=False)
    from app import main
    importlib.reload(main)

    with pytest.raises(RuntimeError, match="at least 32 bytes"):
        main.validate_auth_configuration()


@pytest.mark.parametrize("token_minutes", ["4", "61"])
def test_unsafe_access_token_lifetime_is_rejected(tmp_path, monkeypatch, token_minutes):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "unsafe-token.sqlite3"))
    monkeypatch.setenv("JWT_SECRET", "test-only-secret-that-is-long-enough")
    monkeypatch.setenv("TOKEN_MINUTES", token_minutes)
    monkeypatch.delenv("OWNER_EMAIL", raising=False)
    monkeypatch.delenv("OWNER_PASSWORD", raising=False)
    from app import main
    importlib.reload(main)

    with pytest.raises(RuntimeError, match="between 5 and 60"):
        main.validate_auth_configuration()


def test_disabling_account_rejects_existing_token_immediately(tmp_path, monkeypatch):
    main, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    assert client.get("/auth/me", headers=owner_headers).status_code == 200
    with main.db_session() as db:
        db.execute("UPDATE users SET active = 0 WHERE email = ?", ("owner@example.com",))
    assert client.get("/auth/me", headers=owner_headers).status_code == 401
    assert client.get("/admin/overview", headers=owner_headers).status_code == 401
    assert client.post("/auth/login", json={"email": "owner@example.com", "password": "a-long-test-owner-password"}).status_code == 401


def test_token_version_is_server_managed(tmp_path, monkeypatch):
    main, client = make_client(tmp_path, monkeypatch)
    login = client.post("/auth/login", json={"email": "owner@example.com", "password": "a-long-test-owner-password", "token_version": 999999, "role": "owner"})
    assert login.status_code == 200
    headers = {"Authorization": "Bearer " + login.json()["access_token"]}
    assert client.get("/auth/me", headers=headers).status_code == 200
    with main.session_scope(main.source_read_sessions) as session:
        account = main.UserRepository(session).get_by_email("owner@example.com")
        assert account.token_version == 0


def test_owner_can_list_disable_and_reenable_staff_with_session_revocation(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    created = create_staff(client, owner_headers, "managed@example.com", "source_manager")
    assert created.status_code == 201
    staff_id = created.json()["id"]

    listed = client.get("/admin/staff", headers=owner_headers)
    assert listed.status_code == 200
    staff = next(item for item in listed.json() if item["id"] == staff_id)
    assert staff["active"] is True
    assert "password_hash" not in staff
    assert "token_version" not in staff

    staff_headers = login_headers(client, "managed@example.com", "a-long-temporary-password")
    disabled = client.patch(
        f"/admin/staff/{staff_id}/status",
        headers=owner_headers,
        json={"active": False},
    )
    assert disabled.status_code == 200
    assert disabled.json()["active"] is False
    assert client.get("/auth/me", headers=staff_headers).status_code == 401
    assert client.post("/auth/login", json={
        "email": "managed@example.com",
        "password": "a-long-permanent-staff-password",
    }).status_code == 401

    enabled = client.patch(
        f"/admin/staff/{staff_id}/status",
        headers=owner_headers,
        json={"active": True},
    )
    assert enabled.status_code == 200
    assert enabled.json()["active"] is True
    assert client.post("/auth/login", json={
        "email": "managed@example.com",
        "password": "a-long-permanent-staff-password",
    }).status_code == 200

    actions = [event["action"] for event in client.get("/admin/audit", headers=owner_headers).json()]
    assert "staff.create" in actions
    assert "staff.disable" in actions
    assert "staff.enable" in actions


def test_staff_status_management_is_owner_only_and_cannot_change_owner_or_self(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    owner_id = client.get("/auth/me", headers=owner_headers).json()["id"]
    created = create_staff(client, owner_headers, "protected@example.com", "auditor")
    staff_id = created.json()["id"]

    assert client.get("/admin/staff").status_code == 401
    assert client.patch(
        f"/admin/staff/{staff_id}/status",
        headers={"Authorization": "Bearer invalid"},
        json={"active": False},
    ).status_code == 401
    assert client.patch(
        f"/admin/staff/{owner_id}/status",
        headers=owner_headers,
        json={"active": False},
    ).status_code == 400

    # Owner rows are never exposed in the staff listing or accepted as staff targets.
    assert all(row["id"] != owner_id for row in client.get("/admin/staff", headers=owner_headers).json())

    auditor_headers = login_headers(client, "protected@example.com", "a-long-temporary-password")
    assert client.get("/admin/staff", headers=auditor_headers).status_code == 403
    assert client.patch(
        f"/admin/staff/{staff_id}/status",
        headers=auditor_headers,
        json={"active": False},
    ).status_code == 403

    assert client.patch(
        f"/admin/staff/{staff_id}/status",
        headers=owner_headers,
        json={"active": False},
    ).status_code == 200
    assert client.patch(
        f"/admin/staff/{staff_id}/status",
        headers=owner_headers,
        json={"active": False},
    ).status_code == 200



def test_owner_assistant_incident_ledger_is_owner_only_and_never_executes_repairs(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")

    created = client.post("/admin/assistant/incidents", headers=owner_headers, json={
        "severity": "warning",
        "title": "Tender source is unreachable",
        "summary": "The last manual check could not reach the configured source.",
        "suggested_action": "Review the source URL and test it manually before changing configuration.",
        "approval_required": False,
    })
    assert created.status_code == 201
    incident = created.json()
    incident_id = incident["id"]
    assert incident["status"] == "open"
    assert incident["approval_required"] is True
    assert incident["execution_performed"] is False

    listed = client.get("/admin/assistant/incidents", headers=owner_headers)
    assert listed.status_code == 200
    assert listed.json()[0]["id"] == incident_id

    assert client.patch(
        f"/admin/assistant/incidents/{incident_id}",
        headers=owner_headers,
        json={"status": "acknowledged"},
    ).json()["status"] == "acknowledged"

    resolved = client.patch(
        f"/admin/assistant/incidents/{incident_id}",
        headers=owner_headers,
        json={"status": "resolved"},
    )
    assert resolved.status_code == 200
    assert resolved.json()["status"] == "resolved"
    assert resolved.json()["execution_performed"] is False

    immutable = client.patch(
        f"/admin/assistant/incidents/{incident_id}",
        headers=owner_headers,
        json={"status": "acknowledged"},
    )
    assert immutable.status_code == 409

    assert client.get("/admin/assistant/incidents").status_code == 401
    assert client.post("/admin/assistant/incidents", json={
        "severity": "critical",
        "title": "Unauthorized",
        "summary": "This request must not be accepted.",
    }).status_code == 401

    events = client.get("/admin/audit", headers=owner_headers).json()
    actions = [event["action"] for event in events]
    assert "assistant.incident.create" in actions
    assert "assistant.incident.acknowledged" in actions
    assert "assistant.incident.resolved" in actions


def test_owner_assistant_diagnostics_are_read_only_and_owner_only(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")

    response = client.get("/admin/assistant/diagnostics", headers=owner_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["mode"] == "read_only"
    assert data["database"] == {"engine": "sqlite", "reachable": True}
    assert data["sources"] == {
        "total": 0,
        "enabled": 0,
        "by_reliability": {},
    }
    assert data["tenders"]["total"] == 0
    assert data["tenders"]["pending_review"] == 0
    assert data["tenders"]["by_status"] == {}
    assert data["checks"] == [
        {"name": "database_connection", "status": "ok"},
        {"name": "source_inventory", "status": "ok"},
        {"name": "tender_review_queue", "status": "ok"},
    ]
    assert data["automation"] == {
        "monitoring_active": False,
        "automatic_repairs_active": False,
        "notifications_active": False,
    }

    assert client.get("/admin/assistant/diagnostics").status_code == 401
    created = create_staff(client, owner_headers, "diagnostics@example.com", "administrator")
    assert created.status_code == 201
    staff_headers = login_headers(client, "diagnostics@example.com", "a-long-temporary-password")
    assert client.get("/admin/assistant/diagnostics", headers=staff_headers).status_code == 403



def test_readiness_endpoint_checks_database_and_hides_connection_errors(tmp_path, monkeypatch):
    main, client = make_client(tmp_path, monkeypatch)

    healthy = client.get("/ready")
    assert healthy.status_code == 200
    assert healthy.json() == {"status": "ready", "checks": {"database": "ok", "authentication": "configured"}}

    monkeypatch.setattr(main, "JWT_SECRET", "")
    auth_unavailable = client.get("/ready")
    assert auth_unavailable.status_code == 503
    monkeypatch.setattr(main, "JWT_SECRET", "test-only-secret-that-is-long-enough")

    class BrokenEngine:
        def connect(self):
            raise RuntimeError("sensitive database connection details")

    monkeypatch.setattr(main, "source_read_engine", BrokenEngine())
    unavailable = client.get("/ready")
    assert unavailable.status_code == 503
    assert unavailable.json() == {"detail": "Service is not ready"}
    assert "sensitive" not in unavailable.text



def test_monitoring_webhook_records_and_resolves_owner_incidents_safely(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    secret = "monitoring-webhook-secret-for-tests-only-32-bytes"
    failure = {"event": "readiness_failed", "run_id": 12345}
    recovery = {"event": "readiness_recovered", "run_id": 12346}

    # The receiver is disabled until a sufficiently strong secret is configured.
    assert client.post("/internal/monitoring/events", json=failure).status_code == 503

    monkeypatch.setenv("MONITORING_WEBHOOK_SECRET", secret)
    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    diagnostics = client.get("/admin/assistant/diagnostics", headers=owner_headers)
    assert diagnostics.status_code == 200
    assert diagnostics.json()["automation"]["notifications_active"] is True
    assert client.post(
        "/internal/monitoring/events",
        headers={"X-Monitoring-Secret": "wrong-secret"},
        json=failure,
    ).status_code == 401

    first = client.post(
        "/internal/monitoring/events",
        headers={"X-Monitoring-Secret": secret},
        json=failure,
    )
    assert first.status_code == 200
    assert first.json()["status"] == "recorded"
    assert first.json()["incident"]["severity"] == "critical"
    assert first.json()["incident"]["approval_required"] is True
    assert first.json()["incident"]["execution_performed"] is False

    # Repeated failed checks update one open incident rather than spamming the owner.
    repeated = client.post(
        "/internal/monitoring/events",
        headers={"X-Monitoring-Secret": secret},
        json=failure,
    )
    assert repeated.status_code == 200
    assert repeated.json()["incident"]["id"] == first.json()["incident"]["id"]
    assert len([
        row for row in client.get(
            "/admin/assistant/incidents",
            headers=login_headers(client, "owner@example.com", "a-long-test-owner-password"),
        ).json()
        if row["title"] == "فشل فحص جاهزية TenderHub"
    ]) == 1

    recovered = client.post(
        "/internal/monitoring/events",
        headers={"X-Monitoring-Secret": secret},
        json=recovery,
    )
    assert recovered.status_code == 200
    assert recovered.json()["status"] == "recovered"
    assert recovered.json()["incident"]["title"] == "عاد فحص جاهزية TenderHub سليماً"

    owner_headers = login_headers(client, "owner@example.com", "a-long-test-owner-password")
    rows = client.get("/admin/assistant/incidents", headers=owner_headers).json()
    assert any(row["title"] == "فشل فحص جاهزية TenderHub" and row["status"] == "resolved" for row in rows)
    assert any(row["title"] == "عاد فحص جاهزية TenderHub سليماً" and row["status"] == "open" for row in rows)

    # A recovery event without an active failure does not create duplicate recovery notices.
    duplicate_recovery = client.post(
        "/internal/monitoring/events",
        headers={"X-Monitoring-Secret": secret},
        json=recovery,
    )
    assert duplicate_recovery.status_code == 200
    assert duplicate_recovery.json() == {"status": "no_open_incident", "incident": None}
