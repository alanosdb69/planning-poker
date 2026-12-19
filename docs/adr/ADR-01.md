# ADR-01 : Choix du langage et de l'organisation du code

- **Date** : 2026-11-07
- **Statut** : acceptée
- **Auteurs** : Alan Borey, Angelo Monteiro Ribeiro
- **Liens** : US-01, US-03, PR #1

## Contexte

Nous devons développer une application de Planning Poker en ligne de commande, maintenable, testable automatiquement avec une CI et facile à cloner/lancer. Il faut aussi pouvoir tester le moteur de règles sans dépendre de l'interface console (`input` / `getpass`).

## Options envisagées

1. **Tout le code dans un seul fichier `main.py`** : rapide au démarrage, mais difficile à tester unitairement et mélange logique métier et affichage console.
2. **Python avec séparation `src/` (`main.py` et `regles.py`) et `tests/` (`test_regles.py`)** : demande une petite rigueur sur les imports (`python -m`), mais isole le moteur de règles pour `pytest` et `pdoc`.

## Décision

Nous retenons **Python 3.12** avec une séparation stricte entre l'interface console (`src/main.py`), la logique de validation des votes (`src/regles.py`) et les tests unitaires (`tests/test_regles.py`).

## Conséquences

- Positives : tests unitaires rapides et isolés dans la CI (`python -m pytest`), génération de documentation propre avec `pdoc`, arborescence conforme au rendu final.
- **Négatives** (ce que l'on accepte de perdre) : obligation de lancer l'application et les outils en mode module (`python -m src.main`, `python -m pytest`, `python -m pdoc`), sinon `ModuleNotFoundError` sur `src`.
- Ce qui nous ferait revenir sur cette décision : un passage à une interface web ou graphique complète qui imposerait une autre structure (ex. framework dédié).
