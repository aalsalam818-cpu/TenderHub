from app.db_config import create_database_engine, database_url_from_environment, is_postgresql_url


def test_database_url_prefers_hosted_database_url(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://user:pass@host/db")
    monkeypatch.setenv("DATABASE_PATH", "/tmp/ignored.sqlite3")
    assert database_url_from_environment() == "postgresql+psycopg://user:pass@host/db"


def test_database_url_falls_back_to_local_sqlite(monkeypatch, tmp_path):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "local.sqlite3"))
    assert database_url_from_environment().startswith("sqlite:///")


def test_engine_supports_sqlite_for_isolated_tests(tmp_path):
    db_path = (tmp_path / "engine.sqlite3").as_posix()
    engine = create_database_engine(f"sqlite:///{db_path}")
    with engine.connect() as connection:
        assert connection.exec_driver_sql("SELECT 1").scalar_one() == 1
    engine.dispose()


def test_sqlite_engine_enables_foreign_keys_on_each_connection(tmp_path):
    db_path = (tmp_path / "foreign-keys.sqlite3").as_posix()
    engine = create_database_engine(f"sqlite:///{db_path}")
    with engine.connect() as connection:
        assert connection.exec_driver_sql("PRAGMA foreign_keys").scalar_one() == 1
    engine.dispose()


def test_postgresql_url_detection():
    assert is_postgresql_url("postgresql+psycopg://user:pass@host/db")
    assert not is_postgresql_url("sqlite:///local.db")


def test_unsupported_database_url_is_rejected():
    try:
        create_database_engine("mysql://user:pass@host/db")
    except ValueError as exc:
        assert "DATABASE_URL" in str(exc)
    else:
        raise AssertionError("Unsupported database URL should be rejected")
