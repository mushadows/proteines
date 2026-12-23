# Créer ou modifier un module

Un module est un plugin Claude Code dans `modules/<nom>/`. Les **agents** (dans ce dépôt) et les **skills** (sur un plugin d'essai, 2026-12-23, Claude Code 2.1.356) ont été essayés. Les **mods** (hooks en modules) ont été essayés avec `orchestre-guard`. Les hooks classiques (commandes shell) viennent de la [documentation officielle](https://code.claude.com/docs/en/plugins-reference) et restent à vérifier.

## Structure
```
modules/<nom>/
├── .claude-plugin/plugin.json   name, description, version, author
├── agents/<agent>.md            un agent
├── skills/<skill>/SKILL.md      une skill
├── hooks/hooks.json             hooks classiques ("hooks") ou mods ("modules")
├── tests/*.test.ts              tests d'un mod
├── evals/<cas>/                 les tests (voir tester.md)
└── README.md                    la fiche (templates/README-module.md)
```
Seul `plugin.json` va dans `.claude-plugin/`. Un `CLAUDE.md` à la racine d'un plugin n'est pas chargé.

## Étapes
1. Vérifier qu'aucun module existant ne fait déjà le travail.
2. Créer le dossier et `plugin.json` :
   ```json
   { "name": "<nom>", "description": "…", "version": "1.0.0", "author": { "name": "…" } }
   ```
3. Écrire le composant (ci-dessous), la fiche et au moins un cas de test.
4. Ajouter `{ "name": "<nom>", "source": "./modules/<nom>" }` à `.claude-plugin/marketplace.json` et une ligne au catalogue du `README.md`.
5. `python3 scripts/check.py`, puis les tests, puis commit et push.

## Un agent
```markdown
---
name: <agent>
description: Ce qu'il fait, et dans quel cas l'appeler. C'est ce texte qui déclenche la délégation.
tools: Read, Grep, Glob
model: haiku | sonnet | opus | inherit
effort: low | medium | high
omitClaudeMd: true
---

Le prompt : entrée attendue, méthode, règles, format de sortie.
```
- `name` et `description` sont obligatoires.
- Dans un plugin, `hooks`, `mcpServers`, `permissionMode` et `initialPrompt` sont **ignorés**.
- L'agent est renommé `<plugin>:<agent>` : ce qui l'appelait par son ancien nom doit changer.
- Donner le moins d'outils possible. Avec `Bash`, une consigne « lecture seule » n'est pas une protection technique : l'écrire dans les limites.

## Une skill
Une procédure que Claude charge quand la demande correspond à sa description. Fichier `modules/<nom>/skills/<skill>/SKILL.md`, appelée `/<plugin>:<skill>` :
```markdown
---
name: bonjour
description: Salue une personne au format maison. À utiliser quand on demande de saluer quelqu'un.
---

Réponds exactement : « Salut <prénom>, format maison. »
```
- `---` sur la première ligne du fichier ; la description dit **quand** s'en servir.
- Garder moins de 500 lignes ; les fichiers annexes (exemples, scripts) vont dans le dossier de la skill.
- Étapes ensuite identiques : `plugin.json`, fiche, cas de test, catalogue. `claude plugin validate` doit afficher `skills: <plugin>:<skill>`.

## Un mod (hooks en modules)
Du code TypeScript qui réagit aux événements de Claude Code : bloquer un outil, en ajouter un, dessiner un panneau.
- `hooks/hooks.json` : `{ "modules": ["./register.tsx"] }`
- `hooks/register.tsx` exporte `register`.
- `claude plugin validate` liste les événements accrochés ; un hook qui bloque doit avoir un `.catch` qui refuse.
- Tests : `tests/*.test.ts`, lancés par `claude plugin test modules/<nom>` (gratuit).
- Un outil ajouté s'appelle `mcp__<plugin>__<outil>`. Un agent du même plugin s'appelle `<plugin>:<agent>` : le code qui reconnaît l'agent par son nom doit accepter ce préfixe.

## OpenCode
- **Skills :** les `SKILL.md` se chargent tels quels (essayé avec OpenCode 2.6.7). Copier le dossier de la skill dans `.opencode/skills/` ; ne rien dupliquer dans le module. Les agents y portent leur nom court (`auditeur`, pas `auditeur:auditeur`).
- **Agents :** le format diffère (`mode`, `permissions`), la version vit dans le même module, sous `opencode/<agent>.md`, sans ligne `model:` pour rester indépendante du fournisseur. La copier dans `.opencode/agents/`.
- **Mods :** un mod Claude Code n'a pas de version OpenCode.

Quand un agent change, changer les deux versions.

## Modifier un module
On le modifie **ici**, jamais dans une copie installée.
1. Changer le composant, puis relancer ses tests.
2. Augmenter `version` dans `plugin.json` : sans cela, les machines ne voient pas la mise à jour. Correctif `1.0.1`, ajout `1.1.0`, changement incompatible `2.0.0`.
3. Mettre la fiche et ses mesures à jour, commit, push.

## Retirer un module
Supprimer son dossier, son entrée dans `marketplace.json` et sa ligne de catalogue. Dire dans le message de commit ce qui le remplace.

## Avant de publier
Aucun nom de personne ou d'entreprise, aucune adresse IP, aucun chemin personnel, aucun secret. Un module dérivé du travail de quelqu'un demande son accord et le cite.
