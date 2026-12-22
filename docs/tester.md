# Tester et mesurer un module

## 1. Contrôler la structure (gratuit)
```bash
python3 scripts/check.py
claude plugin validate modules/<nom>
```
`validate` signale aussi ce que l'annuaire officiel d'Anthropic exigerait (licence, icône) : sans effet sur cette librairie.

## 2. Essayer en local
```bash
claude --plugin-dir modules/<nom>
```

## 3. Écrire un cas
```
evals/<cas>/prompt.md
evals/<cas>/graders/<critère>.md
```
`prompt.md` :
```markdown
---
description: ce que le cas prouve
max_turns: 8
allowed_tools: [Read, Grep, Glob, Agent]
---
La demande, avec toutes les données nécessaires dans le texte.
```
Juger la réponse (`graders/reponse.md`) :
```markdown
---
type: llm
---
Ce que la réponse doit contenir, et ce qu'elle ne doit pas inventer.
```
Vérifier que l'agent a bien été lancé (`graders/delegue.md`) :
```markdown
---
type: tool_used
tool: Agent
arm: with-only
input_match: '"subagent_type"\s*:\s*"<plugin>:<agent>"'
---
```
Pour une skill, `graders/charge.md` vérifie qu'elle a été chargée (mettre `Skill` dans `allowed_tools`) :
```markdown
---
type: tool_used
tool: Skill
input_match: '"skill"\s*:\s*"(?:[\w-]+:)?<skill>"'
---
```
Et un contrôle gratuit sur le texte de la réponse, sans juge :
```markdown
---
type: regex
pattern: 'format maison'
---
```

Un cas dont la demande **nomme** le module prouve qu'il fonctionne, pas que Claude le choisit seul. Pour tester le déclenchement, décrire le besoin sans le nommer.

## Cas avec un vrai mini-projet
Pour créer des fichiers avant la demande, ajouter à côté de `prompt.md` :
```yaml
# case.yaml
schema_version: "1.1"
name: <cas>
context:
  scaffold_script: fixture.sh
```
`fixture.sh` part d'un dossier vide et n'est lancé qu'avec `--scaffold` (c'est du shell exécuté sous ton compte : ne le faire que pour ses propres cas). Sans cette option, le cas tourne sur un dossier vide et échoue pour une mauvaise raison. Un cas qui demande `Bash` a aussi besoin de `--allow-tools Bash`.
```bash
claude plugin eval modules/explorer --scaffold --case valeur-surchargee --runs 1 --no-publish
claude plugin eval modules/auditeur --scaffold --case trois-ecarts --runs 1 --no-publish
claude plugin eval modules/audit-securite --scaffold --allow-tools Bash --case traversee-filtree --runs 1 --no-publish
claude plugin eval modules/verificateur --scaffold --allow-tools Bash --case test-complaisant --runs 1 --no-publish
```
Format tiré de la documentation officielle : les fichiers se chargent (vérifié avec `--max-cost-usd 0`, 2.1.356), aucun cas n'a encore été lancé.

## 4. Lancer
```bash
claude plugin eval modules/<nom> --runs 1 --ablation none --no-publish   # essai rapide
claude plugin eval modules/<nom> --runs 3 --no-publish                   # avec et sans le module
```
- Chaque essai est un vrai appel au modèle : il consomme du quota. `--max-cost-usd` fixe un plafond.
- **Sans `--no-publish`, le rapport est publié sur claude.ai** quand le compte le permet.
- Les résultats vont dans `evals/results/`, ignoré par git.
- `--json <fichier>` donne coût et durée de chaque essai.

## 5. Lire le résultat
WITH = avec le module, W/OUT = sans, Δ = différence. **Δ = 0 avec deux réussites veut dire que le cas est trop facile**, pas que le module est inutile. Pour mesurer un gain, il faut un cas que Claude seul rate parfois.

Reporter dans la fiche : date, version de Claude Code, modèle, nombre d'essais, résultats des deux bras. Sans mesure, écrire « non mesuré ».
