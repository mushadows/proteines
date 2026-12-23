# verificateur

Contrôle d'un travail contre ses critères. Agent Claude Code, appelé `verificateur:verificateur` une fois installé.

## Quand l'utiliser
- Oui : vérifier un travail terminé avant de le commiter.
- Non : pour corriger : il ne corrige rien.

## Installer, mettre à jour, retirer
```bash
claude plugin marketplace add mushadows/proteines   # une seule fois
claude plugin install verificateur@proteines
claude plugin marketplace update proteines && claude plugin update verificateur@proteines
claude plugin uninstall verificateur@proteines
```
Une mise à jour prend effet au redémarrage de Claude Code.

## Fiche
| | |
|---|---|
| Modèle | sonnet, effort medium |
| Outils | Read, Grep, Glob, Bash |
| Dépendances | aucune |
| Claude Code | testé en 2.1.356 |
| OpenCode | non fourni |

## Comment il marche
Lance build et tests, puis juge chaque critère `respecté`, `non respecté` ou `non vérifiable`, avec la preuve. Le prompt complet : [`agents/verificateur.md`](agents/verificateur.md).

## Limites
- La lecture seule est imposée par son prompt, pas techniquement : il dispose de Bash.
- Sa description cite `/orchestre`, qui n'est pas dans cette librairie.
- Exécute les commandes de build et de test du projet : à n'utiliser que sur du code de confiance.

## Tests et mesures
Cas : [`evals/critere-viole`](evals/critere-viole). Commande : `claude plugin eval modules/verificateur --runs 3 --no-publish`.

Mesuré le 2026-12-22, Claude Code 2.1.356, 3 essais par bras, juge Haiku, modèle de session : celui par défaut, `claude-opus-5-6` (relevé sur un essai du même jour, pas sur ceux-ci).

| | Avec le module | Sans |
|---|---|---|
| Réussite | 3/3 | 3/3 |
| Coût équivalent API par essai | 0.092 $ | 0.113 $ |
| Durée par essai | 18.0 s | 19.3 s |

Non testé :
- La demande nommait l'agent : son **déclenchement spontané** d'après sa description n'est pas testé.
- Les données étaient dans la demande, sans fichier à lire : la lecture d'un vrai projet, `git diff`, le build et les tests n'ont **pas été essayés**.

**À lire avec prudence :** un seul cas, simple, réussi aussi sans le module. Il prouve que l'agent est lancé et répond juste, **pas** qu'il fait mieux. L'écart de coût et de durée reste indicatif.

## Origine
Adapté de `conspicio-ok/claude-dotfiles`, avec l'accord de l'auteur.

Cas plus dur `evals/test-complaisant`. Mesuré le 2026-12-23 (Claude Code 2.1.356, modèle par défaut non noté au rapport, 1 essai par bras) : réussi avec et sans le module (aucun écart) ; l'agent n'a **pas** été appelé. Le cas reste trop facile pour mesurer un gain.

## Version OpenCode
`opencode/verificateur.md` : le copier dans `.opencode/agents/` d'un projet ou dans le dossier `agents/` de la configuration OpenCode. Retirer : supprimer le fichier. Mettre à jour : recopier.
Aucun modèle n'est imposé ; conseillé : sonnet, en ajoutant `model: <fournisseur>/<modèle>` à l'en-tête. Les droits sont appliqués par OpenCode ; le shell reste ouvert, sa limite à la lecture ne tient qu'à la consigne.
