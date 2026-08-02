# Hetzner database and GoDaddy setup boundary

This file records the safe integration boundary for the credentials that have not been supplied yet.

## Hetzner PostgreSQL

The application accepts a provider-issued `DATABASE_URL` through the deployment environment. The production checks require a PostgreSQL URL and refuse a silent SQLite fallback. The `/readyz` endpoint performs a minimal database connectivity check without returning connection details.

When the database is provisioned:

- Use a dedicated application role with only the permissions needed by the deployed schema.
- Require TLS in the connection URL when supported by the provider.
- Store the URL only in the deployment secret store.
- Run `flask --app wsgi init-db` as a controlled release step, not automatically on every web process start.
- Back up the database and verify restoration before publishing a live contact or content workflow.

## GoDaddy domain automation

The starter does not call GoDaddy. When domain automation is approved, provide `GODADDY_API_KEY` and `GODADDY_API_SECRET` only through the deployment environment or a protected GitHub environment. Keep the integration in a narrow service boundary, restrict it to the required DNS operations, and require an explicit production approval before writes.

Never test domain writes from a pull request, fork, preview deployment, or a shell command that prints the environment. Use a separate credential for each environment and rotate it after the integration is validated.
