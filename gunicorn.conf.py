"""Conservative Gunicorn defaults for a small production web process."""

import os


def _positive_int(name: str, default: int) -> int:
    try:
        value = int(os.getenv(name, str(default)))
    except ValueError:
        return default
    return value if value > 0 else default


bind = "0.0.0.0:8000"
workers = _positive_int("WEB_CONCURRENCY", 2)
threads = 2
timeout = 30
graceful_timeout = 30
keepalive = 5
accesslog = "-"
errorlog = "-"
capture_output = True
loglevel = os.getenv("LOG_LEVEL", "info")
