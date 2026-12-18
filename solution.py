
def solution(labyrinthe):

    depart = None
    arrivee = None

    for ligne in range(len(labyrinthe)):
        for colonne in range(len(labyrinthe[ligne])):

            if labyrinthe[ligne][colonne] == 'S':
                depart = (ligne, colonne)

            elif labyrinthe[ligne][colonne] == 'D':
                arrivee = (ligne, colonne)

    if depart is None or arrivee is None:
        return None

    file = [depart]
    cases_visitees = [depart]
    parents = {}

    deplacements = [
        (-1, 0), 
        (1, 0),  
        (0, -1),  
        (0, 1) 
    ]

    while len(file) > 0:

        position = file.pop(0)
        ligne = position[0]
        colonne = position[1]

        if position == arrivee:
            break

        for deplacement in deplacements:

            nouvelle_ligne = ligne + deplacement[0]
            nouvelle_colonne = colonne + deplacement[1]

            if nouvelle_ligne < 0 or nouvelle_ligne >= len(labyrinthe):
                continue

            if nouvelle_colonne < 0 or nouvelle_colonne >= len(labyrinthe[0]):
                continue

            voisin = (nouvelle_ligne, nouvelle_colonne)

            # Éviter les murs
            if labyrinthe[nouvelle_ligne][nouvelle_colonne] == 1:
                continue

            # Éviter les cases déjà visitées
            if voisin in cases_visitees:
                continue

            cases_visitees.append(voisin)
            parents[voisin] = position
            file.append(voisin)

    if arrivee not in cases_visitees:
        return None

    chemin = []
    position = arrivee

    while position != depart:
        chemin.append(position)
        position = parents[position]

    chemin.append(depart)
    chemin.reverse()

    return chemin


labyrinthe = [
    ['S', 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 'D']
]

print(solution(labyrinthe))
