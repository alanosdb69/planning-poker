# ADR-02 : Décisions sur les règles de validation des votes

- **Date** : 2026-11-22
- **Statut** : acceptée
- **Auteurs** : Alan Borey, Angelo Monteiro Ribeiro
- **Liens** : `src/regles.py`, `tests/test_regles.py`, PR #1, table de décision R2

## Contexte

Le moteur doit évaluer une liste de votes selon la règle choisie (`strict` ou `moyenne`) et le numéro de tour, tout en gérant les cas particuliers (premier tour à l'unanimité, carte `?`, unanimité `café`, liste vide). Nous devons aussi pouvoir ajouter une nouvelle règle sans casser les règles existantes.

## Options envisagées

1. **Une seule grande fonction `evaluer_votes` avec des `if / elif` imbriqués** : simple au début, mais difficile à lire et à étendre si on ajoute d'autres règles plus tard.
2. **Fonctions dédiées par règle reliées par un dictionnaire `REGLES_DISPONIBLES`** : demande un peu plus de découpage, mais chaque règle reste courte, isolée et extensible sans modifier les autres.

## Décision

Nous représentons les règles avec des fonctions dédiées enregistrées dans le dictionnaire `REGLES_DISPONIBLES` dans `src/regles.py`. Le premier tour exige l'unanimité, la carte `?` déclenche un nouveau tour, et l'unanimité sur `café` déclenche le statut `"pause"` (sauvegarde JSON).

## Conséquences

- Positives : code lisible et facilement extensible, 6 tests unitaires qui valident chaque cas de la table de décision dans la CI.
- **Négatives** (ce que l'on accepte de perdre) : légèrement plus de code de structure (dictionnaire + fonctions séparées) pour seulement deux règles implémentées (`strict` et `moyenne`).
- Ce qui nous ferait revenir sur cette décision : un besoin de règles dépendant de l'historique complet des tours précédents ou de pondérations par rôle de joueur.
