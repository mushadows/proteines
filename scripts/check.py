#!/usr/bin/env python3
"""Contrôle la cohérence de la librairie. Sortie 1 au moindre écart."""
import json, re, shutil, subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors = []
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
listed = {p["name"]: p["source"] for p in market["plugins"]}
modules = {p.name: p for p in (root / "modules").iterdir() if p.is_dir()}
catalogue = (root / "README.md").read_text()

for name in sorted(listed.keys() | modules.keys()):
    path = modules.get(name)
    if path is None:
        errors.append(f"{name}: dans marketplace.json sans dossier")
        continue
    if listed.get(name) != f"./modules/{name}":
        errors.append(f"{name}: absent ou mal placé dans marketplace.json")
    if f"modules/{name}/README.md" not in catalogue:
        errors.append(f"{name}: absent du catalogue")
    if not (path / "README.md").is_file():
        errors.append(f"{name}: fiche README.md manquante")
    unit = list(path.glob("tests/*.test.ts"))
    if not unit and not list(path.glob("evals/*/graders/*.md")):
        errors.append(f"{name}: aucun test")
    if unit and shutil.which("claude"):
        run = subprocess.run(["claude", "plugin", "test", str(path)], capture_output=True, text=True)
        if run.returncode:
            errors.append(f"{name}: claude plugin test échoue")
    manifest = path / ".claude-plugin/plugin.json"
    data = json.loads(manifest.read_text()) if manifest.is_file() else {}
    if data.get("name") != name or not data.get("version"):
        errors.append(f"{name}: plugin.json sans nom correct ou sans version")
    if shutil.which("claude"):
        run = subprocess.run(["claude", "plugin", "validate", str(path)], capture_output=True, text=True)
        if run.returncode:
            errors.append(f"{name}: claude plugin validate échoue")

private = re.compile(r"\b(?:192\.168|10\.\d{1,3})\.\d{1,3}\.\d{1,3}\b|[\w.+-]+@(?:gmail|outlook|hotmail|yahoo)\.\w+")
for f in subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=root, capture_output=True, text=True).stdout.split():
    if private.search((root / f).read_text(errors="ignore")):
        errors.append(f"{f}: adresse IP privée ou e-mail personnel")

print("\n".join(errors) or f"OK : {len(modules)} modules")
sys.exit(1 if errors else 0)
