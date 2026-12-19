# Planning Poker

![CI](https://github.com/alanosdb69/planning-poker/actions/workflows/ci.yml/badge.svg)

Application console en Python permettant à une équipe de réaliser des sessions d'estimation en Planning Poker.
Elle gère le chargement d'un backlog JSON, le vote caché, la validation selon la règle choisie (`strict` ou `moyenne`), la mise en pause via la carte `café` et l'export final des estimations.

## Installation et lancement

### Prérequis
- Python 3.12 (ou supérieur)
- `pip`

### Installation
```bash
git clone https://github.com/alanosdb69/planning-poker.git
cd planning-poker
pip install -r requirements.txt
```

### Lancer l'application
```bash
python -m src.main
```

### Lancer les tests automatisés
```bash
python -m pytest
```

## Formats des fichiers JSON et règles

Les exemples complets sont disponibles dans le dossier [`exemples/`](exemples/) :
- **Backlog d'entrée** : [`exemples/backlog.json`](exemples/backlog.json) — contient le nom du projet et la liste des fonctionnalités (`id`, `titre`).
- **Sauvegarde café** : [`exemples/sauvegarde_partie.json`](exemples/sauvegarde_partie.json) — enregistrée automatiquement lorsqu'il y a unanimité sur `café` ; contient `joueurs`, `regle`, `backlog` et `index_courant`.
- **Export final** : [`exemples/export_estimations.json`](exemples/export_estimations.json) — généré en fin de partie avec le nom du projet, la règle utilisée et chaque fonctionnalité estimée.

### Règles de validation
Lors de la création d'une nouvelle partie, l'application demande de choisir la règle dans la console (`strict` ou `moyenne`) :
- **`strict`** : exige l'unanimité des joueurs pour valider une estimation.
- **`moyenne`** : le premier tour exige l'unanimité ; à partir du deuxième tour, la validation peut se faire selon la moyenne (gérée dans `src/regles.py` via `REGLES_DISPONIBLES`).
- Dans tous les cas, l'unanimité sur `café` met la partie en pause avec sauvegarde, et la présence de `?` relance un tour de vote.

## Documentation générée

La documentation du code est générée automatiquement avec `pdoc` (`python -m pdoc src.main src.regles -o site`) à chaque exécution de la CI sur la branche `main`.
Elle est disponible en **artefact téléchargeable** dans l'onglet **Actions** du dépôt GitHub (ouvrir le dernier run vert de `CI`, section *Artifacts*).

## Choix et limites

Nous avons choisi Python pour sa simplicité de mise en œuvre et séparé l'application en deux modules : `src/regles.py` pour la logique de validation des votes et `src/main.py` pour l'interface console et la gestion des fichiers JSON (voir `docs/adr/ADR-01.md`). Les règles de validation (`strict` et `moyenne`) sont regroupées dans un dictionnaire `REGLES_DISPONIBLES` afin de pouvoir en ajouter d'autres sans modifier le reste du moteur (voir `docs/adr/ADR-02.md`). Les tests unitaires sont lancés automatiquement avec `pytest`.

Côté limites, l'application fonctionne uniquement en ligne de commande et sur un seul poste (pas de mode réseau multi-utilisateurs ni d'interface graphique). Les chemins vers le backlog, la sauvegarde et l'export final sont actuellement fixés dans `src/main.py` (il n'est pas encore possible de passer un fichier JSON en argument). Enfin, le vote caché repose sur `getpass` dans le terminal, ce qui n'est pas toujours très ergonomique selon l'environnement utilisé, et une seule sauvegarde est gérée à la fois.
