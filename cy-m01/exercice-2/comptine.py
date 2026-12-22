# Exercice 2 : la comptine. Les 26 lettres forment un cercle, et la clé dit jusqu'à combien on compte.
import math
import secrets

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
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
