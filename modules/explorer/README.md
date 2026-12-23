# explorer

Recherche en lecture seule, peu coûteuse. Agent Claude Code, appelé `explorer:explorer` une fois installé.

## Quand l'utiliser
- Oui : retrouver un fichier, un bout de code ou une décision quand il faut plusieurs recherches.
- Non : pour un chemin déjà connu.

## Installer, mettre à jour, retirer
```bash
claude plugin marketplace add mushadows/proteines   # une seule fois
claude plugin install explorer@proteines
claude plugin marketplace update proteines && claude plugin update explorer@proteines
claude plugin uninstall explorer@proteines
```
Une mise à jour prend effet au redémarrage de Claude Code.

## Fiche
| | |
|---|---|
| Modèle | haiku, effort low |
| Outils | Read, Grep, Glob |
| Dépendances | aucune |
| Claude Code | testé en 2.1.356 |
| OpenCode | non fourni |

## Comment il marche
Cherche le terme exact, puis élargit une fois. S'il ne trouve rien, il le dit au lieu d'inventer. Rapport de 10 lignes au plus. Le prompt complet : [`agents/explorer.md`](agents/explorer.md).

## Limites
- Ne lance aucune commande.
- Rapporte des faits, sans analyse.

## Tests et mesures
Cas : [`evals/introuvable`](evals/introuvable). Commande : `claude plugin eval modules/explorer --runs 3 --no-publish`.

Mesuré le 2026-12-22, Claude Code 2.1.356, 3 essais par bras, juge Haiku, modèle de session : celui par défaut, `claude-opus-5-6` (relevé sur un essai du même jour, pas sur ceux-ci).

| | Avec le module | Sans |
|---|---|---|
| Réussite | 3/3 | 3/3 |
| Coût équivalent API par essai | 0.070 $ | 0.142 $ |
| Durée par essai | 14.3 s | 24.0 s |

Non testé :
- La demande nommait l'agent : son **déclenchement spontané** d'après sa description n'est pas testé.

**À lire avec prudence :** un seul cas, simple, réussi aussi sans le module. Il prouve que l'agent est lancé et répond juste, **pas** qu'il fait mieux. L'écart de coût et de durée reste indicatif.

## Origine
Adapté de `conspicio-ok/claude-dotfiles`, avec l'accord de l'auteur.

Cas plus dur `evals/valeur-surchargee`. Mesuré le 2026-12-23 (Claude Code 2.1.356, modèle par défaut non noté au rapport, 1 essai par bras) : réussi avec et sans le module (aucun écart) ; l'agent n'a **pas** été appelé. Le cas reste trop facile pour mesurer un gain.

## Version OpenCode
`opencode/explorer.md` : le copier dans `.opencode/agents/` d'un projet ou dans le dossier `agents/` de la configuration OpenCode. Retirer : supprimer le fichier. Mettre à jour : recopier.
Aucun modèle n'est imposé ; conseillé : haiku, en ajoutant `model: <fournisseur>/<modèle>` à l'en-tête. Les droits sont appliqués par OpenCode (lecture et recherche seulement).
