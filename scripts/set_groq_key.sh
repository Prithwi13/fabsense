#!/usr/bin/env bash
# Save your Groq API key to the project's .env (gitignored, excluded from Docker images and the Space bundle).
# The key is read with hidden input and never printed.
set -euo pipefail
cd "$(dirname "$0")/.."
read -rs -p "Paste your Groq API key (hidden), then Enter: " k; echo
k="$(printf '%s' "$k" | tr -d "[:space:]'\"")"     # drop stray quotes/spaces from pasting (Docker would keep them)
[ -n "$k" ] || { echo "No key entered."; exit 1; }
touch .env; chmod 600 .env
grep -v '^GROQ_API_KEY=' .env > .env.tmp || true
printf 'GROQ_API_KEY=%s\n' "$k" >> .env.tmp; mv .env.tmp .env; chmod 600 .env
echo "Saved to .env (length ${#k} characters)."
