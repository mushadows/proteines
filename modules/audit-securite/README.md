# audit-securite

Audit de sécurité d'un diff. Agent Claude Code, appelé `audit-securite:audit-securite` une fois installé.

## Quand l'utiliser
- Oui : après une modification d'API, d'authentification ou de données utilisateur.
- Non : pour auditer un projet entier.

## Installer, mettre à jour, retirer
```bash
claude plugin marketplace add mushadows/proteines   # une seule fois
claude plugin install audit-securite@proteines
claude plugin marketplace update proteines && claude plugin update audit-securite@proteines
claude plugin uninstall audit-securite@proteines
```
Une mise à jour prend effet au redémarrage de Claude Code.

## Fiche
| | |
|---|---|
| Modèle | opus, effort medium |
| Outils | Read, Grep, Glob, Bash |
| Dépendances | aucune |
| Claude Code | testé en 2.1.356 |
| OpenCode | non fourni |

## Comment il marche
Se limite aux lignes modifiées et à ce qu'elles touchent, puis rend `conforme` ou `non conforme` avec le chemin d'exploitation. Le prompt complet : [`agents/audit-securite.md`](agents/audit-securite.md).

## Limites
- Il dispose de Bash. Sa lecture seule n'est imposée techniquement que si [`orchestre-guard`](../orchestre-guard/README.md) est installé ; sinon elle ne tient qu'à son prompt.
- Sa description cite `/security-audit`, qui n'est pas dans cette librairie.
- Tourne sur Opus : plus gourmand en quota que les autres.
- Ne remplace pas un audit humain ni un scanner.

## Tests et mesures
Cas : [`evals/injection-sql`](evals/injection-sql). Commande : `claude plugin eval modules/audit-securite --runs 3 --no-publish`.

Mesuré le 2026-12-22, Claude Code 2.1.356, 3 essais par bras, juge Haiku, modèle de session : celui par défaut, `claude-opus-5-6` (relevé sur un essai du même jour, pas sur ceux-ci).

| | Avec le module | Sans |
|---|---|---|
| Réussite | 3/3 | 3/3 |
| Coût équivalent API par essai | 0.127 $ | 0.149 $ |
| Durée par essai | 23.7 s | 28.0 s |

Non testé :
- La demande nommait l'agent : son **déclenchement spontané** d'après sa description n'est pas testé.
- Les données étaient dans la demande, sans fichier à lire : la lecture d'un vrai projet, `git diff`, le build et les tests n'ont **pas été essayés**.

**À lire avec prudence :** un seul cas, simple, réussi aussi sans le module. Il prouve que l'agent est lancé et répond juste, **pas** qu'il fait mieux. L'écart de coût et de durée reste indicatif.

## Origine
Adapté de `conspicio-ok/claude-dotfiles`, avec l'accord de l'auteur.

## Skills
| Appel | Rôle |
|---|---|
| `/audit-securite:security-audit [projet]` | audit d'un projet entier, code et service déployé |
| `/audit-securite:pentest-self [service]` | test d'intrusion non destructif sur ses propres services |

`pentest-self` ne sonde rien sans liste de cibles (`~/.config/proteines/pentest-self.md` ou donnée dans la session). Ces garde-fous sont des consignes, pas une protection technique. Essai du 2026-12-23 sur une application locale à 3 failles semées (1 passage par skill, Sonnet) : les 3 trouvées par chacun, la route saine non accusée, aucun fichier modifié.

Cas plus dur `evals/traversee-filtree`. Mesuré le 2026-12-23 (Claude Code 2.1.356, modèle par défaut non noté au rapport, 1 essai par bras) : réussi avec et sans le module (aucun écart) ; l'agent n'a **pas** été appelé. Le cas reste trop facile pour mesurer un gain.

## Version OpenCode
`opencode/audit-securite.md` : le copier dans `.opencode/agents/` d'un projet ou dans le dossier `agents/` de la configuration OpenCode. Retirer : supprimer le fichier. Mettre à jour : recopier.
Aucun modèle n'est imposé ; conseillé : sonnet, en ajoutant `model: <fournisseur>/<modèle>` à l'en-tête. Les droits sont appliqués par OpenCode ; le shell reste ouvert, sa limite à la lecture ne tient qu'à la consigne.

Les skills `security-audit` et `pentest-self` se copient de même dans `.opencode/skills/` (non essayés sous cette forme).
