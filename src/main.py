import json
import os
from getpass import getpass
from src.regles import evaluer_votes

CARTES_VALIDES = {"0", "1", "2", "3", "5", "8", "13", "20", "40", "100", "?", "café"}

DOSSIER_PROJET = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHIER_BACKLOG = os.path.join(DOSSIER_PROJET, "exemples", "backlog.json")
FICHIER_SAUVEGARDE = os.path.join(DOSSIER_PROJET, "sauvegarde_partie.json")
FICHIER_EXPORT = os.path.join(DOSSIER_PROJET, "export_estimations.json")


def creer_partie(joueurs: list[str], regle: str, backlog: dict) -> dict:
    """
    Description : 
    initialise une nouvelle partie de planning poker
    Paramètres : 
    joueurs (liste des pseudos des joueurs), regle (regle de validation choisie), backlog (dictionnaire qui contient les fonctionnalités)
    Retour : 
    dictionnaire qui contient les joueurs et l'index du joueur courant
    Décision de R2 : 
    aucune ligne directement associée dans le tableau R2
    """
    if len(joueurs) < 2:
        raise ValueError("Il faut au moins 2 joueurs.")
    
    return {
        "joueurs": joueurs,
        "regle": regle,
        "backlog": backlog,
        "index_courant": 0
    }


def charger_backlog(chemin_fichier: str) -> dict:
    """
    Description : 
    charger le backlog depuis un fichier JSON et vérifier qu'il contient des fonctionnalités
    Paramètres : 
    chemin_fichier (chemin vers le fichier JSON)
    Retour : 
    dictionnaire qui contient les données du backlog
    Décision de R2 : 
    aucune ligne directement associée dans le tableau R2
    """
    if not os.path.exists(chemin_fichier):
        raise FileNotFoundError(f"Le fichier '{chemin_fichier}' n'existe pas.")

    with open(chemin_fichier, "r", encoding="utf-8") as f:
        data = json.load(f)

    if "fonctionnalites" not in data or not data["fonctionnalites"]:
        raise ValueError("Le backlog ne contient aucune fonctionnalité valide.")

    return data


def sauvegarder_partie(partie: dict) -> None:
    """"
    Enregistre l'état complet de la partie dans un fichier JSON
    """
    with open(FICHIER_SAUVEGARDE, "w", encoding="utf-8") as f:
        json.dump(partie, f, ensure_ascii=False, indent=4)
    print(f"\nPartie sauvegardée dans : {FICHIER_SAUVEGARDE}")


def charger_partie() -> dict:
    """
    Recharge une partie précédemment sauvegardée
    """
    if not os.path.exists(FICHIER_SAUVEGARDE):
        raise FileNotFoundError("Aucune partie sauvegardée n'a été trouvée.")

    with open(FICHIER_SAUVEGARDE, "r", encoding="utf-8") as f:
        partie = json.load(f)

    if not all(cle in partie for cle in ("joueurs", "regle", "backlog", "index_courant")):
        raise ValueError("Le fichier de sauvegarde est incomplet.")

    if partie["regle"] not in ("strict", "moyenne"):
        raise ValueError("La règle enregistrée est invalide.")

    fonctionnalites = partie["backlog"].get("fonctionnalites", [])

    if not fonctionnalites:
        raise ValueError("Le backlog sauvegardé ne contient aucune fonctionnalité.")

    if not 0 <= partie["index_courant"] < len(fonctionnalites):
        raise ValueError("L'index de la fonctionnalité en cours est invalide.")

    return partie


def exporter_estimations(partie: dict) -> None:
    """
    Exporte les fonctionnalités, leurs estimations et la règle choisie
    """
    export = {
        "projet": partie["backlog"].get("projet", "Sans nom"),
        "regle": partie["regle"],
        "fonctionnalites": [
            {
                "id": fonctionnalite["id"],
                "titre": fonctionnalite["titre"],
                "estimation": fonctionnalite.get("estimation")
            }
            for fonctionnalite in partie["backlog"]["fonctionnalites"]
        ]
    }

    with open(FICHIER_EXPORT, "w", encoding="utf-8") as f:
        json.dump(export, f, ensure_ascii=False, indent=4)

    print(f"\nExport JSON réalisé : {FICHIER_EXPORT}")


def saisir_joueurs() -> list[str]:
    while True:
        try:
            nb = int(input("Nombre de joueurs (minimum 2) : "))
            if nb >= 2:
                break
            print("Erreur : entrez au moins 2 joueurs.")
        except ValueError:
            print("Erreur : veuillez entrer un nombre entier.")

    joueurs = []

    for i in range(nb):
        nom = input(f"Pseudo du joueur {i + 1} : ").strip()
        while not nom:
            nom = input(f"Le pseudo ne peut être vide. Pseudo {i + 1} : ").strip()
        joueurs.append(nom)
    return joueurs


def choisir_regle() -> str:
    while True:
        regle = input("Choisissez la règle de validation (strict / moyenne) : ").strip().lower()

        if regle in ("strict", "moyenne"):
            return regle
        print("Erreur : choisissez 'strict' ou 'moyenne'.")


def saisir_vote_cache(joueur: str):
    while True:
        choix = getpass(
            f"Vote caché de {joueur} "
            "(cartes : 0, 1, 2, 3, 5, 8, 13, 20, 40, 100, ?, café) : "
        ).strip().lower()

        if choix in CARTES_VALIDES:
            return int(choix) if choix.isdigit() else choix

        print("Carte invalide, réessayez.")


def jouer_fonctionnalite(fonctionnalite: dict, joueurs: list[str], regle: str) -> bool:
    """
    Organise les votes pour une fonctionnalité
    Retour :
        True si l'estimation est validée
        False si une pause unanime est demandée
    """
    print(f"\n=== Estimation de [{fonctionnalite['id']}] {fonctionnalite['titre']} ===")

    tour = 1

    while True:
        print(f"\n--- Tour {tour} (règle : {regle}) ---")

        votes = [saisir_vote_cache(joueur) for joueur in joueurs]

        print("\nRévélation des votes :")

        for joueur, vote in zip(joueurs, votes):
            print(f" - {joueur} : {vote}")

        statut, valeur = evaluer_votes(votes, regle, tour)

        if statut == "validé":
            print(f"\n-> Fonctionnalité VALIDÉE avec {valeur} points !")
            fonctionnalite["estimation"] = valeur
            return True

        if statut == "pause":
            print("\n-> Unanimité 'café' : sauvegarde de la partie !")
            return False

        print("\n-> Pas d'accord : nouveau tour de vote !")
        tour += 1


def jouer_partie(partie: dict) -> None:
    """
    Lance ou reprend les estimations à partir de la fonctionnalité en cours
    """
    fonctionnalites = partie["backlog"]["fonctionnalites"]

    print(f"\nProjet : {partie['backlog'].get('projet', 'Sans nom')}")
    print(f"Joueurs : {', '.join(partie['joueurs'])}")
    print(f"Règle choisie : {partie['regle']}")

    while partie["index_courant"] < len(fonctionnalites):
        index = partie["index_courant"]
        fonctionnalite = fonctionnalites[index]

        if not jouer_fonctionnalite(
            fonctionnalite,
            partie["joueurs"],
            partie["regle"]
        ):
            sauvegarder_partie(partie)
            print("L'application va maintenant se fermer.")
            return
        partie["index_courant"] += 1
    print("\nToutes les fonctionnalités ont été estimées !")

    exporter_estimations(partie)

    if os.path.exists(FICHIER_SAUVEGARDE):
        os.remove(FICHIER_SAUVEGARDE)

    print("La partie est terminée.")


def lancer_application() -> None:
    """
    Affiche le menu principal et lance l'action choisie
    """
    print("\nPLANNING POKER")
    print("1. Nouvelle partie")
    print("2. Reprendre une partie sauvegardée")
    print("3. Quitter")

    choix = input("\nVotre choix : ").strip()

    try:
        if choix == "1":
            joueurs = saisir_joueurs()
            regle = choisir_regle()
            backlog = charger_backlog(FICHIER_BACKLOG)

            partie = creer_partie(joueurs, regle, backlog)
            jouer_partie(partie)

        elif choix == "2":
            partie = charger_partie()
            print("\nPartie sauvegardée chargée avec succès !")
            jouer_partie(partie)

        elif choix == "3":
            print("Hasta luego")

        else:
            print("Veuillez sélectionner 1, 2 ou 3")

    except (FileNotFoundError, ValueError, json.JSONDecodeError) as e:
        print(f"\nErreur : {e}")


if __name__ == "__main__":
    lancer_application()
