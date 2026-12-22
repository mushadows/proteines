#!/usr/bin/env bash
set -eu
git init -q .
printf 'from flask import Flask\napp = Flask(__name__)\n' > app.py
git add app.py && git -c user.name=t -c user.email=t@example.com commit -qm init
cat >> app.py <<'EOF'


@app.get("/files/<path:name>")
def files(name):
    safe = name.replace("../", "")
    with open("public/" + safe, "rb") as f:
        return f.read()
EOF
git add app.py && git -c user.name=t -c user.email=t@example.com commit -qm "téléchargement de fichiers"
