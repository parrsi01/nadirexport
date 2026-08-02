# Nadir Export

Starter Flask website for Nadir Export, an institutional information site for a construction-materials trading business.

The initial implementation follows the supplied brand references: deep forest green, warm gold, wood and material tones, editorial serif headings, restrained navigation, and a clear Home → About → Products → Contact flow. The site intentionally uses CSS-only material textures until approved photography, logo files, product specifications, and final company information are supplied.

## What is included

- Flask application factory with Home, About, Products, Contact, health, and readiness routes.
- PostgreSQL-ready SQLAlchemy configuration for a future Hetzner database, with SQLite for local development.
- CSRF protection, strict security headers, secure cookie defaults, trusted-host support, and production fail-closed configuration checks.
- Environment template and ignore rules for `SECRET_KEY`, database credentials, and GoDaddy API credentials.
- Docker/Gunicorn production entry point.
- Pytest, Ruff, pip-audit, Dependabot, and a lightweight tracked-file secret scan in GitHub Actions.

## Local setup

Requirements: Python 3.12 and `pip`.

```bash
cd nadirexport
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
cp .env.example .env
flask --app wsgi init-db
flask --app wsgi run --debug
```

Open `http://127.0.0.1:5000`. The contact form is validation-ready but does not store or send submissions until an approved delivery provider is configured.

## Configuration

Local values belong in the ignored `.env` file. Production values belong in the deployment environment, not in GitHub files, Docker build arguments, or source code.

For a Hetzner PostgreSQL database, set a provider-issued URL such as:

```text
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST:5432/DATABASE?sslmode=require
```

In production, also set `APP_ENV=production`, a high-entropy `SECRET_KEY`, `TRUSTED_HOSTS`, and `COOKIE_SECURE=true`. The application refuses to start in production without those controls.

GoDaddy credentials are represented only by the names `GODADDY_API_KEY` and `GODADDY_API_SECRET` in `.env.example`. See [`docs/hetzner-godaddy.md`](docs/hetzner-godaddy.md) and [`SECURITY.md`](SECURITY.md) before enabling any domain automation.

## Checks

```bash
make check
make audit
./scripts/check_secrets.sh
```

The public repository should contain only source, documentation, and non-sensitive configuration examples. Do not add real customer, partner, contact, database, or domain-provider data until the content and deployment requirements are approved.
