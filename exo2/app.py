import json  # Module standard et encodage JSON (diapos 33 et 49).
from math import isfinite  # Import d'une fonction du module math (diapo 49).


# Chaque compte est un dictionnaire dans la liste C (diapos 31 et 32).
C = [
    {"nom": "compte1", "solde": 1000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 3000},
]


def deposer(c: dict, somme: float) -> str:
    # Paramètres annotés et validation d'un montant positif et fini (diapos 34, 35 et 41).
    if not isfinite(somme) or somme <= 0:
        raise ValueError("Le montant du dépôt doit être positif et fini.")

    # Calcul du nouveau solde avant de modifier le dictionnaire (diapos 31 et 34).
    solde = c["solde"] + somme
    if not isfinite(solde):
        raise ValueError("Le solde après le dépôt doit rester fini.")
    c["solde"] = solde
    # Le dictionnaire de résultat est encodé en JSON (diapo 33).
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


def retirer(c: dict, somme: float) -> str:
    # Les conditions vérifient le montant et empêchent un découvert (diapos 34 et 35).
    if not isfinite(somme) or somme <= 0:
        raise ValueError("Le montant du retrait doit être positif et fini.")
    if somme > c["solde"]:
        raise ValueError("Le solde du compte est insuffisant.")

    # Mise à jour du dictionnaire et encodage du résultat (diapos 31, 33 et 34).
    c["solde"] -= somme
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


def afficher(c: list) -> str:
    # La boucle additionne les soldes de la liste, puis encode le total (diapos 33, 34 et 37).
    total = 0
    for compte in c:
        total += compte["solde"]
    return json.dumps({"total": total})


def filtre1000(c: list) -> str:
    # La compréhension combine parcours, condition et création de dictionnaires (diapos 31 et 39).
    comptes = [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in c
        if compte["solde"] >= 1000
    ]
    return json.dumps(comptes)  # Encodage de la liste en JSON (diapo 33).


def trier(c: list) -> str:
    # sorted crée une nouvelle liste et la fonction lambda choisit la clé du tri (diapo 42).
    comptes_tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)
    # La compréhension adapte les clés au format JSON attendu (diapos 31, 33 et 39).
    comptes = [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in comptes_tries
    ]
    return json.dumps(comptes)


# Point d'entrée pour tester les opérations et afficher leurs résultats (diapos 16 et 55).
if __name__ == "__main__":
    print(deposer(C[0], 250))
    print(retirer(C[1], 100))
    print(afficher(C))
    print(filtre1000(C))
    print(trier(C))
