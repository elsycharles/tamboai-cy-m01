# Exercice 4 : la fraction à étages f(x) = d + 1 / (a + 1 / (d + x)), calculée modulo un grand nombre premier.
# Un nombre premier : tout nombre de 1 à P - 1 a alors un inverse, et un seul.
P = 2**127 - 1


# Trouve le nombre qui, multiplié par x, donne 1 modulo p ; 0 n'a pas d'inverse, donc il reste 0.
def inverse(x, p=P):
    x %= p
    return pow(x, -1, p) if x else 0


# Protège un nombre ; avec -d et -a, la même fonction fait le chemin du retour.
def f(x, d, a, p=P):
    etage_du_bas = inverse(d + x, p)
    return (d + inverse(a + etage_du_bas, p)) % p
