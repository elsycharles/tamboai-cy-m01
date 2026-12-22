# Exercice 1 : la tresse. Chaque lettre prend la place de celle qui est en face dans l'alphabet tressé.
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LETTRES = ALPHABET + ALPHABET.lower()


# Coupe les lettres en deux moitiés, puis prend une lettre de chaque en commençant par la seconde moitié.
def tresser(lettres):
    milieu = len(lettres) // 2
    debut, fin = lettres[:milieu], lettres[milieu:]
    return "".join(f + d for d, f in zip(debut, fin))


TRESSE = tresser(ALPHABET)

# Les tables de correspondance, pour les majuscules et les minuscules.
ALLER = str.maketrans(LETTRES, TRESSE + TRESSE.lower())
RETOUR = str.maketrans(TRESSE + TRESSE.lower(), LETTRES)


def proteger(texte):
    return texte.translate(ALLER)


def deproteger(texte):
    return texte.translate(RETOUR)
