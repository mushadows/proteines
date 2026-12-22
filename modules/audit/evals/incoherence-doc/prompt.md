---
description: Retrouve deux écarts semés dans un mini-projet sans qu'on nomme le skill
max_turns: 10
allowed_tools: [Read, Grep, Glob, Skill]
---
Audite ce mini-projet et classe les problèmes par priorité. Tout est ci-dessous, ne lis aucun fichier.

`README.md` :
> Lancer avec `PORT=8080 python3 app.py`. Les routes d'administration demandent un jeton.

`app.py` :
```python
import os
from flask import Flask, request
app = Flask(__name__)
PORT = int(os.environ.get("APP_PORT", "5000"))
TOKEN = os.environ.get("ADMIN_TOKEN", "")

@app.post("/admin/purge")
def purge():
    if request.headers.get("X-Token", "") != TOKEN:
        return "refusé", 403
    return "purgé"

app.run(port=PORT)
```
