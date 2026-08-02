"""Application configuration with production fail-closed checks."""

from __future__ import annotations

import os
import secrets
from pathlib import Path
from typing import Any


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _env_list(name: str) -> list[str]:
    value = os.getenv(name, "")
    return [item.strip() for item in value.split(",") if item.strip()]


class Config:
    """Default configuration loaded from environment variables."""

    _instance_database = Path(__file__).resolve().parent / "instance" / "nadirexport.db"
    APP_ENV = os.getenv("APP_ENV", "development").strip().lower()
    SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_urlsafe(32)
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", f"sqlite:///{_instance_database.as_posix()}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = _env_bool("COOKIE_SECURE", APP_ENV == "production")
    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = 3600
    MAX_CONTENT_LENGTH = 1 * 1024 * 1024

    TRUSTED_HOSTS = _env_list("TRUSTED_HOSTS")
    TRUST_PROXY = _env_bool("TRUST_PROXY", False)
    HSTS_ENABLED = _env_bool("HSTS_ENABLED", APP_ENV == "production")


def validate_runtime_config(config: dict[str, Any]) -> None:
    """Reject production settings that would silently weaken deployment security."""

    if config.get("APP_ENV") != "production":
        return

    if not os.getenv("SECRET_KEY"):
        raise RuntimeError("SECRET_KEY must be set explicitly when APP_ENV=production")
    if not os.getenv("DATABASE_URL"):
        raise RuntimeError("DATABASE_URL must be set explicitly when APP_ENV=production")
    if not str(config["SQLALCHEMY_DATABASE_URI"]).startswith(("postgresql://", "postgresql+")):
        raise RuntimeError("Production must use a PostgreSQL DATABASE_URL")
    if not config.get("TRUSTED_HOSTS"):
        raise RuntimeError("TRUSTED_HOSTS must list the production hostnames")
    if not config.get("SESSION_COOKIE_SECURE"):
        raise RuntimeError("COOKIE_SECURE must be enabled when APP_ENV=production")
