# Hetzner database and GoDaddy setup boundary

This file records the safe integration boundary for the credentials that have not been supplied yet.

## Temporary shared-host preview

The initial public preview is designed to run beside the existing SouthPaw K9 service on the same
Hetzner server. Nadir Export uses its own Unix user, Python virtual environment, systemd service,
loopback port, SQLite preview database, and Nginx hostname. This avoids a second billable server
while keeping application files and process permissions separate.

The preview hostname is `nadirexport.178-105-93-4.sslip.io`. It is temporary infrastructure, not
the final company domain. When the GoDaddy domain is approved, replace the hostname in Nginx and
`TRUSTED_HOSTS`, issue a certificate for the final hostnames, set `COOKIE_SECURE=true` and
`HSTS_ENABLED=true`, then move the database to the approved Hetzner PostgreSQL service before
switching `APP_ENV` to `production`.

The current live preview is [https://nadirexport.178-105-93-4.sslip.io](https://nadirexport.178-105-93-4.sslip.io).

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
