import pytest
from app import create_app


@pytest.fixture()
def app():
    application = create_app(
        {
            "TESTING": True,
            "WTF_CSRF_ENABLED": False,
            "SECRET_KEY": "test-only-secret",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "TRUSTED_HOSTS": [],
        }
    )
    with application.app_context():
        from app.extensions import db

        db.create_all()
    yield application


@pytest.fixture()
def client(app):
    return app.test_client()
