# Exercice 2 : la comptine. Les 26 lettres forment un cercle, et la clé dit jusqu'à combien on compte.
import math
import secrets
import sys

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LETTRES = ALPHABET + ALPHABET.lower()
# Le plus petit nombre divisible par 1, 2, 3, ... 26 : au-delà, les mêmes ordres de sortie reviennent.
CLE_MAXIMALE = math.lcm(*range(1, 27))


# Compte jusqu'au nombre donné, fait sortir la lettre désignée, puis repart de la suivante jusqu'au cercle vide.
def compter(cercle, nombre):
    cercle, place, sorties = list(cercle), 0, ""
    while cercle:
        place = (place + nombre - 1) % len(cercle)
        sorties += cercle.pop(place)
    return sorties


# Tire une clé au hasard, entre 2 et la clé maximale.
def nouvelle_cle():
    return 2 + secrets.randbelow(CLE_MAXIMALE - 1)


# Donne l'ordre de sortie des lettres ; la clé 1 est refusée, car elle garde l'ordre de départ.
def preparer(cle):
    if not 2 <= cle <= CLE_MAXIMALE:
        raise ValueError(f"la clé doit être entre 2 et {CLE_MAXIMALE}")
    return compter(ALPHABET, cle)


# Refuse ce qui n'est pas une lettre : ce caractère resterait lisible dans le message protégé.
def verifier(texte):
    for position, caractere in enumerate(texte, start=1):
        if caractere not in LETTRES:
            raise ValueError(f"« {caractere} » (position {position}) n'est pas une lettre de A à Z")


# Remplace A par la première lettre sortie, B par la deuxième, et ainsi de suite.
def proteger(texte, cle):
    sorties = preparer(cle)
    verifier(texte)
    return texte.translate(str.maketrans(LETTRES, sorties + sorties.lower()))


# Refait la même comptine, puis fait le remplacement dans l'autre sens.
def deproteger(texte, cle):
    sorties = preparer(cle)
    verifier(texte)
    return texte.translate(str.maketrans(sorties + sorties.lower(), LETTRES))


def lire_cle(texte):
    if not texte.isdecimal():
        raise ValueError(f"la clé « {texte} » n'est pas un nombre")
    return int(texte)


# Exemple : python3 comptine.py proteger 243 BADGE
def main(arguments):
    actions = {"proteger": proteger, "deproteger": deproteger}
    try:
        if arguments == ["nouvelle-cle"]:
            print(nouvelle_cle())
        elif len(arguments) == 3 and arguments[0] in actions:
            action, cle, texte = arguments
            print(actions[action](texte, lire_cle(cle)))
        else:
            sys.exit("Usage : python3 comptine.py nouvelle-cle | proteger CLE TEXTE | deproteger CLE TEXTE")
    except ValueError as erreur:
        sys.exit(f"Erreur : {erreur}")


if __name__ == "__main__":
    main(sys.argv[1:])
