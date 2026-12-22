# Exercice 5 : les dominos. Chaque octet protégé pousse le suivant, et la clé change à chaque octet.
import secrets
import sys

TAILLE_CLE = 16
PASSAGES = 4
TAILLE_HASARD = 16
TEMOINS = bytes(8)


# Fait tourner les 8 bits d'un octet vers la gauche : ceux qui sortent reviennent à droite.
def tourner(octet, crans):
    return (octet << crans | octet >> (8 - crans)) & 0xFF


# Chaque chiffre de la clé, une fois utilisé, pousse le suivant avec l'octet protégé.
def avancer_cle(cle, place, protege):
    suivante = (place + 1) % TAILLE_CLE
    cle[suivante] = (cle[suivante] + cle[place] + protege) % 256


# Un passage : ajouter la clé, combiner avec le voisin déjà protégé, tourner les bits.
def pousser(octets, cle, passage):
    cle, voisin, resultat = bytearray(cle), passage, bytearray()
    for rang, octet in enumerate(octets):
        place = rang % TAILLE_CLE
        voisin = tourner((octet + cle[place]) % 256 ^ voisin, voisin % 8)
        avancer_cle(cle, place, voisin)
        resultat.append(voisin)
    return bytes(resultat)


# Le même passage défait : les trois opérations contraires, dans l'ordre contraire.
def relever(octets, cle, passage):
    cle, voisin, resultat = bytearray(cle), passage, bytearray()
    for rang, protege in enumerate(octets):
        place = rang % TAILLE_CLE
        octet = tourner(protege, 8 - voisin % 8) ^ voisin
        resultat.append((octet - cle[place]) % 256)
        avancer_cle(cle, place, protege)
        voisin = protege
    return bytes(resultat)


# Pousse les dominos dans un sens puis dans l'autre, deux fois : chaque octet finit par toucher tous les autres.
def melanger(octets, cle):
    for passage in range(1, PASSAGES + 1):
        octets = pousser(octets, cle, passage)[::-1]
    return octets


def demelanger(octets, cle):
    for passage in range(PASSAGES, 0, -1):
        octets = relever(octets[::-1], cle, passage)
    return octets


# Tire au hasard une clé de 16 octets.
def nouvelle_cle():
    return secrets.token_bytes(TAILLE_CLE)


def verifier_cle(cle):
    if len(cle) != TAILLE_CLE:
        raise ValueError(f"la clé doit avoir {TAILLE_CLE} octets")


# Ajoute du hasard devant, pour que deux messages identiques diffèrent, et des zéros témoins derrière.
def proteger(message, cle):
    verifier_cle(cle)
    return melanger(secrets.token_bytes(TAILLE_HASARD) + message + TEMOINS, cle)


# Enlève le hasard et les témoins ; si les témoins ont changé, la clé est mauvaise ou le message a été modifié.
def deproteger(protege, cle):
    verifier_cle(cle)
    octets = demelanger(protege, cle)
    if len(octets) < TAILLE_HASARD + len(TEMOINS) or not octets.endswith(TEMOINS):
        raise ValueError("clé incorrecte ou message modifié")
    return octets[TAILLE_HASARD:-len(TEMOINS)]


def depuis_hexadecimal(texte):
    try:
        return bytes.fromhex(texte)
    except ValueError:
        raise ValueError(f"« {texte} » n'est pas écrit en hexadécimal, comme 3FA01B") from None


# Exemple : python3 dominos.py nouvelle-cle, puis python3 dominos.py proteger CLE "Salut Paul 👋"
def main(arguments):
    try:
        if arguments == ["nouvelle-cle"]:
            print(nouvelle_cle().hex())
        elif len(arguments) == 3 and arguments[0] == "proteger":
            print(proteger(arguments[2].encode("utf-8"), depuis_hexadecimal(arguments[1])).hex())
        elif len(arguments) == 3 and arguments[0] == "deproteger":
            print(deproteger(depuis_hexadecimal(arguments[2]), depuis_hexadecimal(arguments[1])).decode("utf-8"))
        else:
            sys.exit("Usage : python3 dominos.py nouvelle-cle | proteger CLE TEXTE | deproteger CLE HEXADECIMAL")
    except ValueError as erreur:
        sys.exit(f"Erreur : {erreur}")


if __name__ == "__main__":
    main(sys.argv[1:])
