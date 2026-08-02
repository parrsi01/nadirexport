#!/usr/bin/env bash
set -euo pipefail

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Run this check from inside the Git repository." >&2
  exit 2
fi

patterns=(
  '-----BEGIN (RSA|EC|OPENSSH|PRIVATE) KEY-----'
  'ghp_[A-Za-z0-9_]{30,}'
  'github_pat_[A-Za-z0-9_]{30,}'
  'xox[baprs]-[A-Za-z0-9-]{20,}'
  "GODADDY_API_(KEY|SECRET)[[:space:]]*=[[:space:]]*[A-Za-z0-9_./-]{8,}"
  "AWS_SECRET_ACCESS_KEY[[:space:]]*=[[:space:]]*[A-Za-z0-9_./-]{8,}"
)

found=0
for pattern in "${patterns[@]}"; do
  matches="$(git grep -nIE -e "$pattern" -- . \
    ':(exclude).env.example' \
    ':(exclude)docs/hetzner-godaddy.md' \
    ':(exclude)SECURITY.md' || true)"
  if [[ -n "$matches" ]]; then
    printf '%s\n' "$matches"
    found=1
  fi
done

if [[ "$found" -ne 0 ]]; then
  echo "Potential secret material found in tracked files." >&2
  exit 1
fi

echo "No configured secret patterns found in tracked files."
