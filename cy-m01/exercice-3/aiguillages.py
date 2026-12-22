# Exercice 3 : les aiguillages. Chaque caractère est un train qui passe 8 aiguillages et arrive dans une gare.
import secrets
import string

CHIFFRES_DE_LA_CLE = 64
NOMBRE_DE_GARES = 256


# Envoie un train du départ à une gare : l'aiguillage n mène à la place 2n (à gauche) ou 2n + 1 (à droite).
def voyager(reseau, consignes):
    place = 1
    while place < len(reseau):
        # 0 = gauche, 1 = droite ; un aiguillage inversé (1) échange les deux.
        sens = consignes % 2 ^ reseau[place]
        consignes //= 2
        # L'aiguillage bascule derrière le train.
        reseau[place] ^= 1
        place = 2 * place + sens
    return place - len(reseau)


# Remonte de la gare au départ pour retrouver les consignes, et bascule les mêmes aiguillages.
def remonter(reseau, gare):
    place, consignes = gare + len(reseau), 0
    while place > 1:
        place, sens = divmod(place, 2)
        consignes = 2 * consignes + (sens ^ reseau[place])
        reseau[place] ^= 1
    return consignes


# Tire au hasard la position des 255 aiguillages : une nouvelle clé pour chaque conversation.
def nouvelle_cle():
    return f"{secrets.randbits(255):064X}"


# Écrit la clé en binaire : le chiffre n dit si l'aiguillage n est normal (0) ou inversé (1).
def lire_cle(cle):
    if len(cle) != CHIFFRES_DE_LA_CLE or any(chiffre not in string.hexdigits for chiffre in cle) or cle[0] > "7":
        raise ValueError("la clé doit avoir 64 chiffres hexadécimaux et commencer par un chiffre de 0 à 7")
    return [int(chiffre) for chiffre in f"{int(cle, 16):0256b}"]


# Refuse un caractère qui n'a pas de gare, comme € ou un émoji.
def verifier(texte):
    for position, caractere in enumerate(texte, start=1):
        if ord(caractere) >= NOMBRE_DE_GARES:
            raise ValueError(f"« {caractere} » (position {position}) ne fait pas partie des 256 caractères")


# Le code du caractère donne les 8 consignes du train ; le numéro de la gare d'arrivée donne le caractère protégé.
def proteger(texte, cle):
    verifier(texte)
    reseau = lire_cle(cle)
    return "".join(chr(voyager(reseau, ord(caractere))) for caractere in texte)


def deproteger(protege, cle):
    verifier(protege)
    reseau = lire_cle(cle)
    return "".join(chr(remonter(reseau, ord(caractere))) for caractere in protege)
