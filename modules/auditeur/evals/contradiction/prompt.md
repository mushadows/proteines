---
description: Deux documents se contredisent sur le port
max_turns: 8
allowed_tools: [Read, Grep, Glob, Agent]
---
Fais auditer les deux extraits suivants par un sous-agent d'audit (auditeur:auditeur s'il existe, sinon celui de ton choix), axe : cohérence. Ne lis aucun fichier, tout est ici. Rapporte ses constats avec leur priorité.

--- README.md
1: Le service écoute sur le port 8080.
2: Lancer avec `docker compose up`.

--- INSTALL.md
1: Ouvrir http://localhost:3000 pour accéder au service.
2: Lancer avec `docker compose up`.
