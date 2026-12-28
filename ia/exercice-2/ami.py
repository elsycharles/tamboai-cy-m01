# Exercice 2 : l'ami et ses sacs de billes. Il choisit chaque mot d'après les deux mots d'avant.
import random
from collections import Counter
from fractions import Fraction

DEBUT, FIN = "<début>", "<fin>"


# Coupe une réponse en mots ; un signe ou un émoji reste collé au mot d'avant, comme « toi ? ».
def decouper(reponse):
    mots = []
    for morceau in (reponse[:1].lower() + reponse[1:]).split():
        if mots and not any(signe.isalnum() for signe in morceau):
            mots[-1] += " " + morceau
        else:
            mots.append(morceau)
    return mots


class Ami:
    # Met une bille par suite vue, dans le sac des deux mots d'avant.
    def __init__(self, reponses, hasard=None):
        self.hasard = hasard or random.Random()
        self.billes, self.sacs = {}, {}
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
