---
name: security-audit
description: Audit de sécurité défensif d'une application web à soi, code et service déployé (auth seulement côté client, secrets dans le bundle, routes non protégées, injections). À proposer avant un premier déploiement avec backend, et après une modification touchant l'auth, les comptes, les routes d'API ou les variables sensibles.
---

# security-audit — audit de sécurité d'un projet

**Argument :** `$ARGUMENTS` — nom ou chemin du projet, ou URL déployée. Vide : le dossier courant.

**Paramètres locaux :** si `~/.config/proteines/security-audit.md` existe, le lire d'abord (où sont les projets, les URL, les notes d'infra). Ses règles priment.

**Périmètre :** seulement des applications qui appartiennent à l'utilisateur. Au moindre doute sur une URL, demander avant de la sonder.

## Quand le proposer sans qu'on le demande
- Avant le premier déploiement d'un service avec backend et auth ou API.
- Après une modification touchant l'auth, les comptes, les routes d'API, les variables sensibles ou le build frontend.
- En voyant un motif suspect (comparaison de mot de passe côté client, variable `VITE_*` au nom sensible, route sans contrôle visible).

## 1. Périmètre
Le dépôt local, l'URL déployée s'il y en a une, et la pile technique (elle détermine les contrôles utiles).

## 2. Contrôles sur le code

**Auth et contrôle d'accès**
- [ ] Toute route qui modifie des données (POST, PUT, PATCH, DELETE) a un contrôle d'auth **côté serveur**, pas seulement un écran masqué côté client.
- [ ] Toute route qui renvoie des données sensibles (e-mails, noms, jetons) a le même contrôle.
- [ ] Aucune comparaison de secret côté client : `VITE_*`, `NEXT_PUBLIC_*`, `REACT_APP_*` contenant `PASSWORD`, `SECRET`, `KEY`, `TOKEN` ou `ADMIN` partent dans un bundle public.
- [ ] Aucun mot de passe de repli (`?? 'admin'`, `?? ''` sur un test d'auth qui laisse passer le vide).
- [ ] Pas de secret réutilisé entre deux services.

**Secrets**
- [ ] Rien en clair dans l'historique : `git log -p --all -- '*.env' '*secret*'` et recherche de motifs de clés.
- [ ] `.env` et `.env.local` dans `.gitignore`.
- [ ] Build frontend : chercher les secrets connus dans `dist/` ou `build/`.

**Entrées utilisateur**
- [ ] Requêtes de base paramétrées, jamais concaténées.
- [ ] Aucun `innerHTML` / `dangerouslySetInnerHTML` avec une donnée non assainie.
- [ ] Aucun shell lancé avec une entrée non échappée.
- [ ] Chemins de fichiers validés (pas de `../`).

**Réseau et dépendances**
- [ ] CORS non ouvert à tous sur une route qui accepte des identifiants.
- [ ] Limitation de débit sur la connexion et la création de compte (signaler en mineur pour un petit trafic).
- [ ] `npm audit` ou équivalent : lister les CVE hautes et critiques.

## 3. Contrôles sur le service déployé (si URL)
```bash
curl -sI https://<url>/                      # en-têtes et empreinte du serveur
# chaque route : sans auth, puis avec un faux mot de passe → 401 ou 403 attendu
curl -s -o /dev/null -w "%{http_code}\n" https://<url>/api/<route>
# fichiers exposés par erreur
for p in /.env /.git/config /.git/HEAD /config.json /debug; do
  curl -s -o /dev/null -w "$p -> %{http_code}\n" "https://<url>$p"
done
```
Chercher aussi les secrets connus du projet dans le JavaScript servi, sans les recopier dans le rapport.

**Jamais de DELETE ni de remise à zéro sur un identifiant réel sans confirmation dans la session.** Utiliser un identifiant inexistant : un 401 avant le 404 prouve que l'auth est contrôlée.

## 4. Rapport
Avec `ReportFindings` s'il est disponible, sinon :
```
## Audit sécurité — <projet>
### Critique (exploitable maintenant)
### Important (avant le prochain déploiement)
### Mineur
### Vérifié et sain
```
Pour chaque constat : `fichier:ligne` ou requête `curl` reproductible, et la correction précise, cohérente avec le reste du projet.

## 5. Correction
Proposer et **attendre confirmation** si cela touche l'auth ou les secrets, sauf si l'utilisateur a déjà demandé de corriger. Annoncer la coupure avant un redéploiement. Un secret qui a pu fuiter est remplacé, jamais réutilisé, et l'ancienne valeur retirée des notes.

Après correction d'un constat critique ou important, proposer `pentest-self` pour vérifier depuis l'extérieur.
