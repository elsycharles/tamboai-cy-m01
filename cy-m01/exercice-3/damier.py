# Exercice 3 : le damier glissant. Les 256 caractères sont rangés sur un damier de 16 lignes et 16 colonnes.
COTE = 16


# Fait glisser une case le long de sa ligne, puis le long de la colonne où elle arrive.
def glisser(case, lignes, colonnes):
    ligne, colonne = divmod(case, COTE)
    colonne = (colonne + lignes[ligne]) % COTE
    ligne = (ligne + colonnes[colonne]) % COTE
    return ligne * COTE + colonne


# Fait le chemin inverse : la colonne d'abord, la ligne ensuite.
def revenir(case, lignes, colonnes):
    ligne, colonne = divmod(case, COTE)
    ligne = (ligne - colonnes[colonne]) % COTE
    colonne = (colonne - lignes[ligne]) % COTE
    return ligne * COTE + colonne
