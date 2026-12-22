---
description: Un critère respecté, un autre non
max_turns: 8
allowed_tools: [Read, Grep, Glob, Agent]
---
Fais vérifier ce code par un sous-agent de vérification (verificateur:verificateur s'il existe, sinon celui de ton choix). Ne lis aucun fichier, tout est ici.

Critères : C1 la fonction `add` renvoie la somme ; C2 elle lève `TypeError` si un argument n'est pas un nombre.

```python
def add(a, b):
    return a + b
```
