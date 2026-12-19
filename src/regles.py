CARTES_FIBONACCI = [0, 1, 2, 3, 5, 8, 13, 20, 40, 100]


def _regle_strict(votes: list) -> tuple:
    """
    Description : 
    applique le comportement de la règle stricte si il y a désaccord
    Paramètres : 
    votes
    Retour : 
    Tuple (revote, None)
    Décision de R2 : 
    lignes 2 et 3 : désaccord en règle stricte ce qui entraine un nouveau vote
    """
    return ("revote", None)
    

def _regle_moyenne(votes: list) -> tuple:
    """
    Description :
    calcule la moyenne et sélectionne la carte Fibonacci la plus proche
    Paramètres : 
    votes
    Retour :
    Tuple (décision, carte)
    Décision de R2 : 
    lignes 5, 6 et 7 : calcul de la moyenne, choix de la carte la plus proche et gestion de l'incertitude
    """
    if any(not isinstance(v, (int, float)) for v in votes):
        return ("revote", None)

    moyenne = sum(votes) / len(votes)
    meilleure_carte = min(
        CARTES_FIBONACCI,
        key=lambda carte: (round(abs(carte - moyenne), 6), -carte)
    )
    return ("validé", meilleure_carte)


#Ajouter une nouvelle règle consiste uniquement à ajouter une fonction et une entrée dans REGLES_DISPONIBLES sans modifier les règles existantes.
REGLES_DISPONIBLES = {
    "strict": _regle_strict,
    "moyenne": _regle_moyenne,
}


def evaluer_votes(votes: list, regle: str, tour: int) -> tuple:
    """
    Description : 
    analyse le votes et détermine le résultat du tour
    Paramètres : 
    votes (liste des votes), regle (regle choisie), tour (le numero du tour)
    Retour : 
    Tuple (décision, valeur)
    Décision de R2 : 
    lignes 1 à 8 : gestion de l'ensemble des situations de vote
    """
    if not votes:
        return ("revote", None)

    if len(set(votes)) == 1:
        carte_unique = votes[0]
        if carte_unique == "café":
            return ("pause", "café")
        if carte_unique == "?":
            return ("revote", None)
        return ("validé", carte_unique)

    if tour == 1:
        return ("revote", None)

    if regle not in REGLES_DISPONIBLES:
        raise ValueError(f"Règle inconnue : {regle}")

    return REGLES_DISPONIBLES[regle](votes)
