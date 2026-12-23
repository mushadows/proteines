# orchestre-guard

Garde-fou d'orchestration : quand Claude lance plusieurs agents qui écrivent, chacun ne peut modifier que les fichiers de sa tâche. Fournit un graphe de tâches et l'agent `orchestre-guard:worker`.

## Quand l'utiliser
- Oui : plusieurs agents écrivent dans le même projet.
- Non : une session simple, sans sous-agent qui écrit.

## Installer, mettre à jour, retirer
```bash
claude plugin marketplace add mushadows/proteines   # une seule fois
claude plugin install orchestre-guard@proteines
claude plugin marketplace update proteines && claude plugin update orchestre-guard@proteines
claude plugin uninstall orchestre-guard@proteines
```
Ne pas le charger en même temps depuis un dossier (`--plugin-dir`, `CLAUDE_CODE_PLUGIN_DIRS`).

## Fiche
| | |
|---|---|
| Contenu | mod (hooks en modules), agent `worker` |
| Outils ajoutés | `mcp__orchestre-guard__pipeline_graph`, `…_start`, `…_done` |
| Modèle du worker | sonnet, effort medium |
| Dépendances | aucune |
| Claude Code | testé en 2.1.339 et 2.1.356, sous Linux |
| Windows | non testé |
| OpenCode | non fourni |

## Comment il marche
1. La session principale déclare le graphe : tâches, dépendances, fichiers de chacune (`pipeline_graph`).
2. Chaque `worker` annonce sa tâche (`pipeline_start`). Avant cela, toute écriture est refusée.
3. `Edit`, `Write` et `NotebookEdit` hors de ses fichiers sont refusés ; `Bash` lui est interdit.
4. Une tâche dont les dépendances ne sont pas finies ne démarre pas.

Il limite aussi le `Bash` de l'agent [`audit-securite`](../audit-securite/README.md) à des commandes de lecture.

## Limites
- Seuls `worker` et `audit-securite` sont contrôlés : les autres agents et la session principale restent libres.
- Les fichiers d'une tâche doivent être dans le dossier de la session.
- Ce n'est pas un bac à sable : il contrôle les outils listés ci-dessus, pas un serveur MCP qui écrirait des fichiers.
- La procédure d'orchestration qui le pilote (`/orchestre`) n'est pas encore dans la librairie.

## Tests et mesures
`claude plugin test modules/orchestre-guard` (gratuit, sans appel au modèle). Comparaison avec et sans le module : non mesurée.

## Origine
Adapté du mod `agents-board` de `conspicio-ok/claude-dotfiles`, avec l'accord de l'auteur.

## Skill
`/orchestre-guard:orchestre <tâche>` : décide s'il faut paralléliser, planifie, attend l'accord, lance les agents avec le verrou, vérifie et synthétise. Paramètres locaux facultatifs : `~/.config/proteines/orchestre.md`. Le skill n'a pas de mesure.

## OpenCode
Pas de version : le verrou est un mod Claude Code, et le skill `orchestre` s'appuie sur ses outils.
