# Security policy

This is a public repository. Treat every committed file as public and permanent.

## Secrets

- Never commit `.env`, database URLs containing credentials, private keys, certificates with private material, API tokens, or real customer/partner information.
- Keep GoDaddy credentials in the deployment secret store as `GODADDY_API_KEY` and `GODADDY_API_SECRET`; do not put them in GitHub repository variables, pull requests, issue text, or Docker build arguments.
- Use separate, least-privilege domain-provider credentials for automation and rotate them after personnel or deployment changes.
- If a credential is exposed, revoke and replace it immediately. Removing it from Git history is not a substitute for rotation.

## Application controls

The starter enables CSRF protection, secure cookie settings, trusted-host support, a restrictive Content Security Policy, clickjacking protection, and production checks that require an explicit secret, PostgreSQL URL, secure cookies, and trusted hostnames.

Before production launch, enable GitHub secret scanning and push protection for the public repository, require review for protected branches, and keep dependency and GitHub Actions updates enabled through Dependabot.

## Reporting

Do not open a public issue for a suspected vulnerability or exposed secret. Use GitHub's private vulnerability reporting for this repository when enabled, or contact the repository owner through a private channel.
