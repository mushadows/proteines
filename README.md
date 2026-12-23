# proteines

Modules IA réutilisables : skills, agents et mods. Chaque module s'installe seul et porte sa fiche : rôle, installation, limites, mesures.

## Catalogue
| Module | Type | Rôle | Outils compatibles |
|---|---|---|---|
| [explorer](modules/explorer/README.md) | agent | recherche en lecture seule, peu coûteuse | Claude Code, OpenCode |
| [auditeur](modules/auditeur/README.md) | agent | audit d'un périmètre de fichiers | Claude Code, OpenCode |
| [audit-securite](modules/audit-securite/README.md) | agent + 2 skills | audit de sécurité d'un diff, d'un projet, test d'intrusion sur ses propres services | Claude Code, OpenCode |
| [verificateur](modules/verificateur/README.md) | agent | contrôle d'un travail contre ses critères | Claude Code, OpenCode |
| [orchestre-guard](modules/orchestre-guard/README.md) | mod + agent + skill | orchestration multi-agents, chaque agent n'écrit que dans ses fichiers |
| [audit](modules/audit/README.md) | skill | audit d'une session, d'un projet ou d'un repo de contexte | Claude Code | Claude Code, OpenCode |

## Utiliser
```bash
claude plugin marketplace add mushadows/proteines      # ajouter la librairie
claude plugin install explorer@proteines               # choisir un module
claude plugin details explorer@proteines               # composants et coût en contexte
claude plugin list                                     # ce qui est installé
claude plugin marketplace update proteines             # rafraîchir le catalogue
claude plugin update explorer@proteines                # mettre à jour (puis redémarrer)
claude plugin uninstall explorer@proteines             # retirer un module
claude plugin marketplace remove proteines             # retirer la librairie et ses modules
```

Sur une machine sans clé SSH GitHub (poste de travail, Windows), ajouter la librairie par son adresse HTTPS :
```bash
claude plugin marketplace add https://github.com/mushadows/proteines.git
```

## Combiner des modules
Chaque module s'installe seul. Une interaction à connaître : `orchestre-guard` limite aussi le `Bash` d'`audit-securite` à la lecture ; sans lui, cette limite ne tient qu'au prompt de l'agent.

## Règle de la librairie
Un module existe **à un seul endroit : ici**. Les configurations personnelles l'installent, elles ne le copient pas. Aucune donnée personnelle ni d'entreprise n'entre dans ce dépôt.

## Documentation
- [Créer ou modifier un module](docs/ajouter-un-module.md)
- [Tester et mesurer](docs/tester.md)

## Licence
[MIT](LICENSE). Les modules adaptés du travail d'autrui le disent dans leur fiche.
