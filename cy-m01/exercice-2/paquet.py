# Exercice 2 : le paquet de cartes. Un mot-clé dit où couper le paquet de 26 lettres avant chaque mélange.
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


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
