# Exercice 1 : la tresse. Chaque lettre prend la place de celle qui est en face dans l'alphabet tressé.
import sys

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


# Refuse ce qui n'est pas une lettre : ce caractère resterait lisible dans le message protégé.
def verifier(texte):
    for position, caractere in enumerate(texte, start=1):
        if caractere not in LETTRES:
            raise ValueError(f"« {caractere} » (position {position}) n'est pas une lettre de A à Z")


def proteger(texte):
    verifier(texte)
    return texte.translate(ALLER)


def deproteger(texte):
    verifier(texte)
    return texte.translate(RETOUR)


# Exemple : python3 tresse.py proteger BADGE
def main(arguments):
    actions = {"proteger": proteger, "deproteger": deproteger}
    if len(arguments) != 2 or arguments[0] not in actions:
        sys.exit("Usage : python3 tresse.py proteger|deproteger TEXTE")
    try:
        print(actions[arguments[0]](arguments[1]))
    except ValueError as erreur:
        sys.exit(f"Erreur : {erreur}")


if __name__ == "__main__":
    main(sys.argv[1:])
