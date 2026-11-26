import json  # Module standard et encodage JSON (diapos 33 et 49).


# Une liste contient les tuples des étudiants (diapos 26 et 28).
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]


def B(note: float) -> bool:
    # Annotations de type et comparaison qui renvoie un booléen (diapos 34 et 41).
    return note >= 10


def A(students: list) -> str:
    # Compréhension de liste et appel de B pour chaque note (diapos 39 et 40).
    # Chaque résultat est un dictionnaire (diapo 31).
    resultats = [
        {"mat": mat, "result": "ADMIS" if B(note) else "AJOURNE"}
        for mat, _, _, note, _ in students
    ]
    # La liste de dictionnaires est encodée en texte JSON (diapo 33).
    return json.dumps(resultats)


def C():
    # Le parcours récupère le matricule et la note de chaque tuple (diapos 28 et 37).
    for mat, _, _, note, _ in students:
        # Le résultat de B détermine le statut affiché (diapos 35 et 40).
        result = "ADMIS" if B(note) else "AJOURNE"
        # Affichage avec print et une chaîne formatée (diapos 16 et 55).
        print(f"{mat}: {result}")


# Point d'entrée exécuté quand on lance directement le script (diapo 55).
if __name__ == "__main__":
    print(A(students))  # Affichage du JSON (diapos 16 et 33).
    C()
