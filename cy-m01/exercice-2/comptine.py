# Exercice 2 : la comptine. Les 26 lettres forment un cercle, et la clé dit jusqu'à combien on compte.

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# Compte jusqu'au nombre donné, fait sortir la lettre désignée, puis repart de la suivante jusqu'au cercle vide.
def compter(cercle, nombre):
    cercle, place, sorties = list(cercle), 0, ""
    while cercle:
        place = (place + nombre - 1) % len(cercle)
        sorties += cercle.pop(place)
    return sorties
