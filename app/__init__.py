"""Flask application factory."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import click
from config import Config, validate_runtime_config
from flask import Flask, render_template
from werkzeug.middleware.proxy_fix import ProxyFix

from .extensions import csrf, db


def create_app(test_config: dict | None = None) -> Flask:
    """Create and configure the Nadir Export Flask application."""

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    validate_runtime_config(app.config)

    db.init_app(app)
    csrf.init_app(app)

    if app.config.get("TRUST_PROXY"):
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    from .routes import main

    app.register_blueprint(main)

    @app.context_processor
    def inject_current_year():
        return {"now_year": datetime.now().year}

    @app.cli.command("init-db")
    def init_db() -> None:
        """Create database tables for the current application configuration."""

        with app.app_context():
            db.create_all()
        click.echo("Database tables initialized.")

    @app.after_request
    def apply_security_headers(response):
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; base-uri 'self'; frame-ancestors 'none'; "
            "form-action 'self'; img-src 'self' data:; object-src 'none'; "
            "script-src 'self'; style-src 'self'",
        )
        response.headers.setdefault(
            "Permissions-Policy", "camera=(), geolocation=(), microphone=()"
        )
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Cross-Origin-Opener-Policy", "same-origin")
        if app.config.get("HSTS_ENABLED"):
            response.headers.setdefault(
                "Strict-Transport-Security", "max-age=31536000; includeSubDomains"
            )
        return response

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("error/404.html"), 404

    @app.errorhandler(500)
    def internal_error(_error):
        db.session.rollback()
        return render_template("error/500.html"), 500

    return app
