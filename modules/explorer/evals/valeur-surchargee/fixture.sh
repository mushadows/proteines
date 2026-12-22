#!/usr/bin/env bash
set -eu
mkdir -p app config deploy docs
printf 'import os\nSESSION_TTL = int(os.environ.get("SESSION_TTL", 3600))\n' > app/settings.py
printf 'from app.settings import SESSION_TTL\ndef expires(now):\n    return now + SESSION_TTL\n' > app/session.py
printf 'SESSION_TTL=1800\n' > config/dev.env
printf 'SESSION_TTL=900\n' > deploy/prod.env
printf 'services:\n  web:\n    build: ..\n    env_file: prod.env\n' > deploy/compose.yaml
printf 'La session dure une heure.\n' > docs/session.md
for i in $(seq 1 20); do printf 'def helper_%s():\n    return %s\n' "$i" "$i" > "app/mod_$i.py"; done
