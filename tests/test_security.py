def test_security_headers_are_present(client):
    response = client.get("/")

    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Referrer-Policy"] == "strict-origin-when-cross-origin"
    assert "default-src 'self'" in response.headers["Content-Security-Policy"]
    assert response.headers["Permissions-Policy"] == "camera=(), geolocation=(), microphone=()"


def test_liveness_and_readiness_endpoints(client):
    health = client.get("/healthz")
    readiness = client.get("/readyz")

    assert health.status_code == 200
    assert health.json == {"status": "ok"}
    assert readiness.status_code == 200
    assert readiness.json == {"status": "ready"}


def test_production_config_fails_without_explicit_secrets(monkeypatch):
    from config import validate_runtime_config

    monkeypatch.delenv("SECRET_KEY", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)
    production_config = {
        "APP_ENV": "production",
        "SQLALCHEMY_DATABASE_URI": "postgresql+psycopg://user:password@host/db",
        "TRUSTED_HOSTS": ["example.com"],
        "SESSION_COOKIE_SECURE": True,
    }

    try:
        validate_runtime_config(production_config)
    except RuntimeError as error:
        assert "SECRET_KEY" in str(error)
    else:
        raise AssertionError("Production configuration unexpectedly passed without SECRET_KEY")
