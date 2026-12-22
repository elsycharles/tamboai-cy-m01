# Exercice 2 : le paquet de cartes. Un mot-clé dit où couper le paquet de 26 lettres avant chaque mélange.
import sys

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LETTRES = ALPHABET + ALPHABET.lower()
LONGUEUR_MINIMALE = 4


# Prend les premières cartes du paquet et les remet dessous.
def couper(paquet, nombre):
    return paquet[nombre:] + paquet[:nombre]


# Prend une carte de chaque moitié à tour de rôle, en commençant par la seconde moitié.
def tresser(paquet):
    milieu = len(paquet) // 2
    return "".join(f + d for d, f in zip(paquet[:milieu], paquet[milieu:]))


# Pour chaque lettre du mot-clé : coupe le paquet à son rang (A = 1, B = 2, ... Z = 26), puis tresse.
def melanger(cle):
    paquet = ALPHABET
    for lettre in cle.upper():
        rang = ALPHABET.index(lettre) + 1
        paquet = tresser(couper(paquet, rang))
    return paquet


# Refuse ce qui n'est pas une lettre : ce caractère resterait lisible dans le message protégé.
def verifier(texte):
    for position, caractere in enumerate(texte, start=1):
        if caractere not in LETTRES:
            raise ValueError(f"« {caractere} » (position {position}) n'est pas une lettre de A à Z")


# Donne le paquet mélangé, ou refuse la clé si elle est trop courte ou si elle ne mélange rien.
def preparer(cle):
    verifier(cle)
    if len(cle) < LONGUEUR_MINIMALE:
        raise ValueError(f"la clé doit avoir au moins {LONGUEUR_MINIMALE} lettres")
    paquet = melanger(cle)
    if paquet == ALPHABET:
        raise ValueError("cette clé remet le paquet dans l'ordre de départ, elle ne protège rien")
    return paquet


# Remplace chaque lettre de l'alphabet par la carte qui est à la même place dans le paquet mélangé.
def proteger(texte, cle):
    paquet = preparer(cle)
    verifier(texte)
    return texte.translate(str.maketrans(LETTRES, paquet + paquet.lower()))


# Fait le remplacement dans l'autre sens, avec le même paquet.
def deproteger(texte, cle):
    paquet = preparer(cle)
    verifier(texte)
    return texte.translate(str.maketrans(paquet + paquet.lower(), LETTRES))


# Exemple : python3 paquet.py proteger MBOTE BADGE
def main(arguments):
    actions = {"proteger": proteger, "deproteger": deproteger}
    if len(arguments) != 3 or arguments[0] not in actions:
        sys.exit("Usage : python3 paquet.py proteger|deproteger CLE TEXTE")
    action, cle, texte = arguments
    try:
        print(actions[action](texte, cle))
    except ValueError as erreur:
        sys.exit(f"Erreur : {erreur}")


if __name__ == "__main__":
    main(sys.argv[1:])
