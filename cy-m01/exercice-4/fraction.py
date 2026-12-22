# Exercice 4 : la fraction à étages f(x) = d + 1 / (a + 1 / (d + x)), calculée modulo un grand nombre premier.
import secrets
import sys

# Un nombre premier : tout nombre de 1 à P - 1 a alors un inverse, et un seul.
P = 2**127 - 1
OCTETS_PAR_NOMBRE = 15
ERREUR_DE_LECTURE = "clé incorrecte ou message abîmé"


# Trouve le nombre qui, multiplié par x, donne 1 modulo p ; 0 n'a pas d'inverse, donc il reste 0.
def inverse(x, p=P):
    x %= p
    return pow(x, -1, p) if x else 0


# Protège un nombre ; avec -d et -a, la même fonction fait le chemin du retour.
def f(x, d, a, p=P):
    etage_du_bas = inverse(d + x, p)
    return (d + inverse(a + etage_du_bas, p)) % p


# Range le texte par groupes de 15 octets ; le 1 ajouté devant garde les zéros du début et la longueur.
def en_nombres(texte):
    octets = texte.encode("utf-8")
    groupes = [octets[debut:debut + OCTETS_PAR_NOMBRE] for debut in range(0, len(octets), OCTETS_PAR_NOMBRE)]
    return [int.from_bytes(b"\x01" + groupe, "big") for groupe in groupes]


# Refait le texte ; si le 1 du début a disparu, le nombre ne correspond à aucun texte.
def en_texte(nombres):
    octets = b""
    for nombre in nombres:
        groupe = nombre.to_bytes(OCTETS_PAR_NOMBRE + 1, "big").lstrip(b"\x00")
        if not groupe.startswith(b"\x01"):
            raise ValueError(ERREUR_DE_LECTURE)
        octets += groupe[1:]
    try:
        return octets.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError(ERREUR_DE_LECTURE) from None


# Tire au hasard les deux paramètres d et a.
def nouvelle_cle():
    return secrets.randbelow(P), 1 + secrets.randbelow(P // 2)


# a commence à 1, car sans a il ne reste qu'un décalage, et s'arrête à P / 2, car ensuite les résultats reviennent.
def verifier_cle(cle):
    d, a = cle
    if not 0 <= d < P or not 1 <= a <= P // 2:
        raise ValueError("d doit être entre 0 et P - 1, et a entre 1 et P / 2")
    return d, a


# d avance de 1 à chaque nombre : deux morceaux de texte identiques donnent deux résultats différents.
def proteger(texte, cle):
    d, a = verifier_cle(cle)
    return [f(x, d + rang, a) for rang, x in enumerate(en_nombres(texte))]


# Applique la même fonction, avec les signes de d et de a changés.
def deproteger(nombres, cle):
    d, a = verifier_cle(cle)
    return en_texte(f(y, -(d + rang), -a) for rang, y in enumerate(nombres))


# Lit des nombres écrits dans un texte, avec le séparateur donné.
def lire_nombres(texte, separateur=None):
    try:
        return [int(nombre) for nombre in texte.split(separateur)]
    except ValueError:
        raise ValueError(f"« {texte} » n'est pas une suite de nombres") from None


def lire_cle(texte):
    cle = lire_nombres(texte, ",")
    if len(cle) != 2:
        raise ValueError("la clé doit avoir deux nombres séparés par une virgule : d,a")
    return cle


# Exemple : python3 fraction.py proteger 5,8 "Bonjour"
def main(arguments):
    try:
        if arguments == ["nouvelle-cle"]:
            print(*nouvelle_cle(), sep=",")
        elif len(arguments) == 3 and arguments[0] == "proteger":
            print(*proteger(arguments[2], lire_cle(arguments[1])))
        elif len(arguments) == 3 and arguments[0] == "deproteger":
            print(deproteger(lire_nombres(arguments[2]), lire_cle(arguments[1])))
        else:
            sys.exit('Usage : python3 fraction.py nouvelle-cle | proteger d,a TEXTE | deproteger d,a "NOMBRES"')
    except ValueError as erreur:
        sys.exit(f"Erreur : {erreur}")


if __name__ == "__main__":
    main(sys.argv[1:])
