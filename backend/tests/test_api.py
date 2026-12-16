import importlib
import os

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


def test_owner_login_and_staff_permissions(tmp_path, monkeypatch):
    main, client = make_client(tmp_path, monkeypatch)
    login = client.post("/auth/login", json={
        "email": "owner@example.com", "password": "a-long-test-owner-password"
    })
    assert login.status_code == 200
    owner_headers = {"Authorization": f"Bearer {login.json()['access_token']}"}
    assert client.get("/admin/overview", headers=owner_headers).status_code == 200

    created = client.post("/admin/staff", headers=owner_headers, json={
        "email": "reviewer@example.com",
        "temporary_password": "a-long-temporary-password",
        "role": "tender_reviewer",
    })
    assert created.status_code == 201

    staff_login = client.post("/auth/login", json={
        "email": "reviewer@example.com", "password": "a-long-temporary-password"
    })
    staff_headers = {"Authorization": f"Bearer {staff_login.json()['access_token']}"}
    assert client.get("/admin/overview", headers=staff_headers).status_code == 403
    assert client.post("/admin/staff", headers=staff_headers, json={
        "email": "other@example.com",
        "temporary_password": "another-long-temporary-password",
        "role": "support",
    }).status_code == 403


def test_protected_routes_reject_anonymous_users(tmp_path, monkeypatch):
    _, client = make_client(tmp_path, monkeypatch)
    assert client.get("/admin/overview").status_code == 401
    assert client.get("/admin/audit").status_code == 401
