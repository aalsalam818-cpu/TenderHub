import importlib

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
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def create_staff(client, owner_headers, email, role):
    return client.post("/admin/staff", headers=owner_headers, json={
        "email": email,
        "temporary_password": "a-long-temporary-password",
        "role": role,
    })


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
