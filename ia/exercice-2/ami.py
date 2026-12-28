# Exercice 2 : l'ami et ses sacs de billes. Il choisit chaque mot d'après les deux mots d'avant.
import random
import re
import sys
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

REPONSES = Path(__file__).with_name("reponses.txt")
DEBUT, FIN = "<début>", "<fin>"
# L'ami ne redit aucune de ses 10 dernières réponses.
RETENUES = 10
# S'il a appris trop peu de réponses pour en inventer, il finit par envoyer le dernier de ses 1 000 brouillons.
BROUILLONS = 1000
QUESTIONS = 10
TIRAGES = 10_000


# Coupe une réponse en mots ; un signe ou un émoji reste collé au mot d'avant, comme « toi ? ».
def decouper(reponse):
    mots = []
    for morceau in (reponse[:1].lower() + reponse[1:]).split():
        if mots and not any(signe.isalnum() for signe in morceau):
            mots[-1] += " " + morceau
        else:
            mots.append(morceau)
    return mots


# Garde seulement les mots, entre deux espaces, pour comparer des réponses sans la ponctuation ni les émojis.
def mots_seuls(reponse):
    return " " + " ".join(re.findall(r"\w+", reponse.lower())) + " "


# Lit les réponses de départ, une par ligne, sans les lignes vides ni celles qui commencent par #.
def lire_reponses(fichier=REPONSES):
    lignes = [ligne.strip() for ligne in fichier.read_text(encoding="utf-8").splitlines()]
    return [ligne for ligne in lignes if ligne and not ligne.startswith("#")]


class Ami:
    # Met une bille par suite vue, dans le sac des deux mots d'avant.
    def __init__(self, reponses, hasard=None):
        self.hasard = hasard or random.Random()
        self.billes, self.sacs = {}, {}
        self.apprises = "|".join(mots_seuls(reponse) for reponse in reponses)
        self.dernieres = deque(maxlen=RETENUES)
        for reponse in reponses:
            mots = [DEBUT, DEBUT] + decouper(reponse) + [FIN]
            for avant, dernier, suite in zip(mots, mots[1:], mots[2:]):
                self.billes.setdefault((avant, dernier), []).append(suite)

    # Annonce la proportion de chaque suite : son nombre de billes, sur toutes celles du sac.
    def proportions(self, avant, dernier):
        billes = self.billes[avant, dernier]
        return {suite: Fraction(nombre, len(billes)) for suite, nombre in Counter(billes).items()}

    # Pioche une bille sans la remettre ; quand le sac est vide, toutes les billes y retournent, mélangées.
    def piocher(self, avant, dernier):
        sac = self.sacs.setdefault((avant, dernier), [])
        if not sac:
            sac.extend(self.billes[avant, dernier])
            self.hasard.shuffle(sac)
        return sac.pop()

    # Écrit un brouillon mot après mot, jusqu'à piocher la fin.
    def ecrire(self):
        mots = [DEBUT, DEBUT]
        while mots[-1] != FIN:
            mots.append(self.piocher(mots[-2], mots[-1]))
        texte = " ".join(mots[2:-1])
        return texte[:1].upper() + texte[1:]

    # Jette les brouillons qui récitent une réponse apprise, même un morceau, et ceux qui viennent d'être dits.
    def repondre(self):
        for _ in range(BROUILLONS):
            brouillon = self.ecrire()
            mots = mots_seuls(brouillon)
            if mots not in self.apprises and mots not in self.dernieres:
                break
        self.dernieres.append(mots)
        return brouillon


# Écrit une proportion en pourcentage, comme 12,5 %.
def pourcentage(proportion):
    return f"{float(100 * proportion):.1f} %".replace(".", ",")


# Exemple : python3 ami.py repondre
def main(arguments):
    ami = Ami(lire_reponses())
    if arguments == ["repondre"]:
        for _ in range(QUESTIONS):
            print(f"Ça va ? – {ami.repondre()}")
    elif len(arguments) == 2 and arguments[0] == "tirages":
        avant, dernier = ([DEBUT, DEBUT] + decouper(arguments[1]))[-2:]
        if (avant, dernier) not in ami.billes:
            sys.exit(f"Erreur : aucune réponse apprise ne continue après « {arguments[1]} »")
        sortis = Counter(ami.piocher(avant, dernier) for _ in range(TIRAGES))
        for suite, proportion in sorted(ami.proportions(avant, dernier).items(), key=lambda s: s[1], reverse=True):
            print(f"« {suite} » : annoncé {pourcentage(proportion)}, sorti {pourcentage(sortis[suite] / TIRAGES)}")
    else:
        sys.exit("Usage : python3 ami.py repondre | tirages DEBUT_DE_REPONSE")


if __name__ == "__main__":
    main(sys.argv[1:])
