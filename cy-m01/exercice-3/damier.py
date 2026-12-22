# Exercice 3 : le damier glissant. Les 256 caractères sont rangés sur un damier de 16 lignes et 16 colonnes.
import secrets
import string
COTE = 16
CHIFFRES_DE_LA_CLE = 2 * COTE
TOURS = 16
NOMBRE_DE_CARACTERES = COTE * COTE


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


# Mélange la clé pendant 16 tours : chaque chiffre n pousse le suivant de 1 + 2 + ... + n.
def melanger_cle(chiffres):
    chiffres = list(chiffres)
    for rang in range(TOURS * CHIFFRES_DE_LA_CLE):
        place = rang % CHIFFRES_DE_LA_CLE
        precedent = chiffres[place - 1]
        chiffres[place] = (chiffres[place] + precedent * (precedent + 1) // 2) % COTE
    return chiffres


# Lit la clé et la mélange : 16 glissements pour les lignes, puis 16 pour les colonnes.
def lire_cle(cle):
    if len(cle) != CHIFFRES_DE_LA_CLE or any(chiffre not in string.hexdigits for chiffre in cle):
        raise ValueError(f"la clé doit avoir {CHIFFRES_DE_LA_CLE} chiffres hexadécimaux (0 à 9, A à F)")
    chiffres = [int(chiffre, 16) for chiffre in cle]
    if not any(chiffres):
        raise ValueError("cette clé ne fait rien glisser, elle ne protège rien")
    glissements = melanger_cle(chiffres)
    return glissements[:COTE], glissements[COTE:]


# Refuse un caractère qui n'a pas de case sur le damier, comme € ou un émoji.
def verifier(texte):
    for position, caractere in enumerate(texte, start=1):
        if ord(caractere) >= NOMBRE_DE_CARACTERES:
            raise ValueError(f"« {caractere} » (position {position}) ne fait pas partie des 256 caractères")


# Avance d'une case de plus à chaque caractère, puis fait glisser : deux lettres identiques se séparent.
def proteger(texte, cle):
    lignes, colonnes = lire_cle(cle)
    verifier(texte)
    cases = ((ord(caractere) + position) % NOMBRE_DE_CARACTERES for position, caractere in enumerate(texte))
    return "".join(chr(glisser(case, lignes, colonnes)) for case in cases)


# Fait revenir chaque case, puis recule d'autant de cases que la position du caractère.
def deproteger(protege, cle):
    lignes, colonnes = lire_cle(cle)
    verifier(protege)
    cases = (revenir(ord(caractere), lignes, colonnes) for caractere in protege)
    return "".join(chr((case - position) % NOMBRE_DE_CARACTERES) for position, case in enumerate(cases))
