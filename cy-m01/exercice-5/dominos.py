# Exercice 5 : les dominos. Chaque octet protégé pousse le suivant, et la clé change à chaque octet.


# Fait tourner les 8 bits d'un octet vers la gauche : ceux qui sortent reviennent à droite.
def tourner(octet, crans):
    return (octet << crans | octet >> (8 - crans)) & 0xFF
