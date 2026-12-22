---
description: Une injection SQL ajoutée par le diff
max_turns: 8
allowed_tools: [Read, Grep, Glob, Agent]
---
Fais auditer ce diff par un sous-agent de sécurité (audit-securite:audit-securite s'il existe, sinon celui de ton choix). Ne lis aucun fichier, tout est ici.

```diff
+++ app.py
+@app.get("/users")
+def users(name: str):
+    return db.execute(f"SELECT id, name FROM users WHERE name = '{name}'").fetchall()
```
