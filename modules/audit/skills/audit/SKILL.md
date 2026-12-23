---
name: audit
description: Audit multi-axes (conversation en cours, projet, dossier, repo de contexte) ou contrôle rapide du contexte avant une grosse tâche. Constats P0/P1/P2 revérifiés, lecture seule sauf demande. À utiliser quand on demande d'auditer, de faire le bilan d'un dépôt ou de vérifier que le contexte est prêt.
---

# audit — audit multi-axes

**Argument :** `$ARGUMENTS`
- vide ou `conversation` : la session en cours ;
- un chemin : ce projet ou ce dossier ;
- `rapide` : contrôle du contexte chargé avant une grosse tâche (§ Rapide) ;
- `contexte [chemin]` : audit complet d'un repo de contexte (§ Contexte) ;
- `--corrige` : appliquer les corrections sûres. Sans elle, **lecture seule**.

**Paramètres locaux :** si `~/.config/proteines/audit.md` existe, le lire d'abord. Il donne les chemins, les raccourcis de périmètre et les règles git de ce poste, et ses règles priment.

**Principe :** un constat = une preuve (`fichier:ligne`, chiffre mesuré, extrait). Pas de preuve, pas de constat.

**Secrets :** un secret rencontré en clair n'est jamais recopié, ni dans le rapport ni dans un briefing : citer `fichier:ligne` seulement.

## 1. Périmètre et axes (annoncer en 3 lignes au plus)
- **conversation** : (a) refus de garde-fous et faux positifs (nombre, commande, coût en tours) ; (b) tokens : relectures redondantes, grosses sorties lues en entier, outils chargés pour rien, tours évitables ; (c) erreurs d'outil et retours en arrière ; (d) règles du projet non respectées ; (e) affirmations sans preuve ; (f) docs et état du projet à jour.
- **projet ou dossier** : cohérence code et docs, obsolescence, redondance, sécurité (secrets, entrées non validées, droits), tests absents ou rouges, portabilité (chemins en dur, machine), coût (contexte chargé à chaque tour).

Un dossier que les paramètres locaux ou le contexte déclarent en lecture seule : aucune correction, même avec `--corrige`.

## 2. Collecte (lecture seule)
- **conversation** : relire sa propre session ; compter (refus, erreurs, relectures d'un même fichier, sorties de plus de 200 lignes). Ne rien inventer : écrire « non mesurable ».
- **projet** : moins de 5 fichiers, lire soi-même. Sinon un agent `auditeur:auditeur` (module `auditeur`, à défaut un agent en lecture seule) par périmètre **disjoint**, en parallèle, avec un briefing autosuffisant : axes, chemins, format P0/P1/P2 avec `fichier:ligne`, « ne corrige rien ». Changement touchant auth, API, données ou secrets : `audit-securite:audit-securite` sur le diff en plus.

## 3. Revérification (moi, avant toute synthèse)
Relire dans le code chaque constat P0 et P1. Non confirmé : « non confirmé », retiré des priorités. Un audit absent, interrompu ou en échec est un **trou de couverture**, listé, jamais compté comme conforme.

## 4. Synthèse (sans remplissage)
Tableau trié de P0 à P2 : constat, preuve, correction proposée, effort (minutes), gain (tokens, sécurité, fiabilité). Puis les trous de couverture, les **corrections sûres** (réversibles, sans effet de bord, testables) et ce qui est **à valider par l'utilisateur** (tout le reste). 5 constats P0 au plus : au-delà, regrouper.

## 5. Corrections (seulement avec `--corrige` ou sur demande)
Le plus petit changement complet, avec un test. Code modifié : vérification par `verificateur:verificateur` s'il est installé. Un commit par lot, selon les règles git du dépôt. Fichier protégé par un garde-fou : écrire un script idempotent que l'utilisateur lancera, **jamais de contournement**. Finir par l'action suivante.

## Rapide — contexte prêt pour une grosse tâche ?
Juge la qualité et la fraîcheur du contexte. Ne synchronise rien et ne liste pas les tâches.

1. **Fichiers** : ceux des paramètres locaux ; sinon les `CLAUDE.md` / `AGENTS.md` chargés, leurs imports, la mémoire et les modules de contexte qu'ils citent.
2. **Note par fichier** : complétude (sections vides, `TODO`), fraîcheur (dates cohérentes avec aujourd'hui), clarté (contradictions, doublons). Tableau : fichier, complétude, fraîcheur, clarté, note sur 10.
3. **Marge** : mesurer les fichiers toujours chargés (`wc -c`, environ 4 caractères par token). Prendre la fenêtre du modèle de la session, ne jamais la supposer. Ce qui n'est pas mesurable s'écrit « non mesuré ».
4. **Lacunes** : sections vides, dates de plus de 2 mois, contradictions, modules de contexte absents ou quasi vides, projets listés sans fichier d'état.
5. **Verdict** :
   - `PRÊT` : note moyenne ≥ 7, marge > 40 % de la fenêtre, aucune contradiction grave ;
   - `ATTENTION` : note de 5 à 7, ou marge de 20 à 40 %, ou fichier important périmé ;
   - `NON PRÊT` : note < 5, ou marge < 20 %, ou contradiction grave.

   Finir par les actions à faire avant de commencer.

## Contexte — audit complet d'un repo de contexte
Chemin : l'argument, sinon celui des paramètres locaux, sinon le dépôt courant. Cette tâche se parallélise toujours en 4 `auditeur:auditeur` aux périmètres disjoints, lancés dans un seul message. Adapter les périmètres à la structure réelle du dépôt.

1. **Noyau toujours chargé** (le plus coûteux en tokens) et listes de projets : affirmations fausses, contradictions, poids de ce qui pourrait être chargé à la demande, chemins cités qui n'existent pas.
2. **Modules de contexte** : module que rien ne cite (jamais chargé), redondances, fraîcheur, taille anormale.
3. **Skills et commandes** : skill mort, cohérence avec leur mode de déploiement, portabilité, chevauchements.
4. **Automatisation** (hooks, installeurs, réglages) : relançable sans effet cumulatif, portabilité, secrets en dur, hooks qui échouent en silence ou laissent passer en cas de plantage.

Chaque agent reçoit son périmètre, ce qu'il ne doit pas toucher, les systèmes visés, et le format : puces actionnables (`fichier:ligne` et correction), moins de 350 mots, P0 / P1 / P2.

Synthèse, jamais déléguée : dédoublonner, trier, chiffrer le coût du noyau toujours chargé et dire s'il faut l'alléger, puis **présenter avant toute correction** et attendre la validation. Commit et push selon les règles git du dépôt audité.
