# audit

Audit d'une session, d'un projet ou d'un repo de contexte. Chaque constat porte sa preuve et les plus graves sont revérifiés avant la synthèse. Lecture seule, sauf demande de correction.

| | |
|---|---|
| Type | skill |
| Appel | `/audit:audit` |
| Claude Code | testé en 2.1.356, sous Linux |
| Fonctionne mieux avec | `auditeur`, `audit-securite`, `verificateur` (facultatifs) |

## Usages
| Argument | Effet |
|---|---|
| (vide) | audit de la session en cours |
| un chemin | audit de ce projet |
| `rapide` | contrôle du contexte avant une grosse tâche, avec verdict |
| `contexte [chemin]` | 4 agents en parallèle sur un repo de contexte |
| `--corrige` | applique les corrections sûres |

## Paramètres locaux
Facultatifs, dans `~/.config/proteines/audit.md` : chemins, raccourcis de périmètre, dossiers en lecture seule, règles git. Ils priment sur le skill.

## Installer
```bash
claude plugin install audit@proteines
claude plugin update audit@proteines       # mettre à jour
claude plugin uninstall audit@proteines    # retirer
```

## Limites
- La lecture seule tient à la consigne, pas à une protection technique.
- Cas `evals/incoherence-doc`. Mesuré le 2026-12-23 (Claude Code 2.1.356, modèle par défaut non noté au rapport, 1 essai par bras) : réussi avec et sans le module (aucun écart) ; le skill a été chargé sans être nommé. Le cas est trop facile pour mesurer un gain.

## Mode contexte
Essai du 2026-12-23 sur un repo de contexte réel (1 passage) : 4 `auditeur` aux périmètres séparés, synthèse avant toute correction, rien d'écrit. Il a trouvé des bogues réels, confirmés ensuite dans le code.

## OpenCode
Copier `skills/audit/` dans `.opencode/skills/` (chargement essayé avec OpenCode 2.6.7, audit complet non essayé).
