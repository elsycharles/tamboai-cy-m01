# Exercice 3 : le damier glissant. Les 256 caractères sont rangés sur un damier de 16 lignes et 16 colonnes.
import secrets
import string
COTE = 16
CHIFFRES_DE_LA_CLE = 2 * COTE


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


# Tire au hasard les 32 chiffres d'une clé : une nouvelle clé pour chaque conversation.
def nouvelle_cle():
    return secrets.token_hex(COTE).upper()


# Lit la clé : 16 glissements pour les lignes, puis 16 pour les colonnes.
def lire_cle(cle):
    if len(cle) != CHIFFRES_DE_LA_CLE or any(chiffre not in string.hexdigits for chiffre in cle):
        raise ValueError(f"la clé doit avoir {CHIFFRES_DE_LA_CLE} chiffres hexadécimaux (0 à 9, A à F)")
    chiffres = [int(chiffre, 16) for chiffre in cle]
    if not any(chiffres):
        raise ValueError("cette clé ne fait rien glisser, elle ne protège rien")
    return chiffres[:COTE], chiffres[COTE:]
