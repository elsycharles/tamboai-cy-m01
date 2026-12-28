import contextlib
import io
import random
import re
import tempfile
import unittest
from collections import Counter
from fractions import Fraction
from pathlib import Path

from ami import DEBUT, FIN, Ami, decouper, lire_reponses, main, mots_seuls

# L'exemple du README : les deux réponses se croisent sur « ça va ».
DEUX_REPONSES = ["Oui, ça va bien, merci", "Moi ça va tranquille, et toi ?"]


class TestDecouper(unittest.TestCase):
    def test_un_signe_reste_colle_au_mot_d_avant(self):
        self.assertEqual(decouper("Ça va, et toi ?"), ["ça", "va,", "et", "toi ?"])
        self.assertEqual(decouper("Super forme 💪"), ["super", "forme 💪"])

    def test_un_emoji_tout_seul_est_une_reponse(self):
        self.assertEqual(decouper("👍"), ["👍"])


class TestBilles(unittest.TestCase):
    def test_exemple_a_la_main(self):
        ami = Ami(DEUX_REPONSES)
        self.assertEqual(ami.billes[DEBUT, DEBUT], ["oui,", "moi"])
        self.assertEqual(ami.billes["ça", "va"], ["bien,", "tranquille,"])
        self.assertEqual(ami.billes["et", "toi ?"], [FIN])

    def test_proportions_annoncees(self):
        ami = Ami(["Ça va bien", "Ça va mieux", "Ça va bien"])
        self.assertEqual(ami.proportions("ça", "va"), {"bien": Fraction(2, 3), "mieux": Fraction(1, 3)})


class TestPiocher(unittest.TestCase):
    # Un sac de 6 billes donne toujours 3 « bien », 2 « mieux » et 1 « super » en 6 tirages, dans un ordre au hasard.
    def test_un_sac_vide_a_donne_toutes_ses_billes(self):
        ami = Ami(["Ça va bien"] * 3 + ["Ça va mieux"] * 2 + ["Ça va super"])
        ordres = set()
        for _ in range(200):
            tirages = [ami.piocher("ça", "va") for _ in range(6)]
            self.assertEqual(Counter(tirages), {"bien": 3, "mieux": 2, "super": 1})
            ordres.add(tuple(tirages))
        self.assertGreater(len(ordres), 30)


class TestEcrire(unittest.TestCase):
    def test_une_seule_reponse_apprise(self):
        self.assertEqual(Ami(["Oui, ça va bien, merci"]).ecrire(), "Oui, ça va bien, merci")

    def test_un_brouillon_peut_croiser_deux_reponses(self):
        ami = Ami(DEUX_REPONSES, random.Random(1))
        nouvelles = {"Moi ça va bien, merci", "Oui, ça va tranquille, et toi ?"}
        self.assertEqual({ami.ecrire() for _ in range(100)}, nouvelles | set(DEUX_REPONSES))

    # Après « très très », le sac a 2 billes « très » et 1 « bien » : « bien » sort au plus tard après 4 « très ».
    def test_une_reponse_finit_toujours(self):
        ami = Ami(["Très très très très bien"])
        for _ in range(1000):
            self.assertLessEqual(len(ami.ecrire().split()), 7)


class TestRepondre(unittest.TestCase):
    def test_comparer_sans_ponctuation_ni_emoji(self):
        self.assertEqual(mots_seuls("Ça va bien, et toi ? 😄"), " ça va bien et toi ")

    # Trois débuts et trois fins donnent 9 réponses, dont 3 apprises : il dit les 6 nouvelles avant de se répéter.
    def test_il_ne_se_repete_pas(self):
        apprises = ["Oui, ça va bien", "Moi ça va mieux", "Ah ça va super"]
        nouvelles = {f"{debut} ça va {fin}" for debut in ("Oui,", "Moi", "Ah") for fin in ("bien", "mieux", "super")}
        for _ in range(100):
            ami = Ami(apprises)
            self.assertEqual({ami.repondre() for _ in range(6)}, nouvelles - set(apprises))

    # « Ça va » est un morceau de « Oui, ça va » : ce serait encore réciter, donc il ne reste que « Oui, ça va bien ».
    def test_un_morceau_d_une_reponse_apprise_est_refuse(self):
        for _ in range(100):
            self.assertEqual(Ami(["Oui, ça va", "Ça va bien", "Ça va, merci"]).repondre(), "Oui, ça va bien")

    def test_avec_une_seule_reponse_apprise_il_se_repete(self):
        ami = Ami(["Ça va bien"])
        self.assertEqual([ami.repondre() for _ in range(3)], ["Ça va bien"] * 3)


class TestReponses(unittest.TestCase):
    def test_au_moins_200_reponses_differentes(self):
        self.assertGreaterEqual(len({mots_seuls(reponse) for reponse in lire_reponses()}), 200)

    # Le dépôt est public : aucune adresse e-mail et aucun numéro de téléphone dans les réponses.
    def test_aucune_donnee_privee(self):
        for reponse in lire_reponses():
            with self.subTest(reponse=reponse):
                self.assertNotRegex(reponse, r"@|\d([ .-]?\d){7}")

    def test_les_commentaires_et_les_lignes_vides_ne_comptent_pas(self):
        with tempfile.TemporaryDirectory() as dossier:
            fichier = Path(dossier) / "reponses.txt"
            fichier.write_text("# Exemple\n\n  Ça va bien  \n", encoding="utf-8")
            self.assertEqual(lire_reponses(fichier), ["Ça va bien"])

    def test_les_proportions_annoncees_font_100_pour_cent(self):
        ami = Ami(lire_reponses())
        for sac in ami.billes:
            self.assertEqual(sum(ami.proportions(*sac).values()), 1)


# Le sac garantit le compte : l'écart avec l'annonce reste plus petit qu'un sac, donc ce test ne dépend pas du hasard.
class TestProportions(unittest.TestCase):
    def verifier(self, ami, sac, sortis):
        for suite, proportion in ami.proportions(*sac).items():
            ecart = abs(sortis[suite] - proportion * sum(sortis.values()))
            self.assertLess(ecart, ami.billes[sac].count(suite))

    def test_dix_mille_tirages_dans_les_vingt_sacs_les_plus_varies(self):
        ami = Ami(lire_reponses())
        for sac in sorted(ami.billes, key=lambda sac: len(set(ami.billes[sac])), reverse=True)[:20]:
            self.verifier(ami, sac, Counter(ami.piocher(*sac) for _ in range(10_000)))

    # Les mots piochés pendant de vraies réponses suivent les mêmes proportions, brouillons jetés compris.
    def test_dix_mille_tirages_pendant_les_reponses(self):
        ami, sortis, nombre = Ami(lire_reponses()), {}, 0
        piocher = ami.piocher

        def noter(*sac):
            suite = piocher(*sac)
            sortis.setdefault(sac, Counter())[suite] += 1
            return suite

        ami.piocher = noter
        while nombre < 10_000:
            ami.repondre()
            nombre = sum(sum(compte.values()) for compte in sortis.values())
        for sac, compte in sortis.items():
            self.verifier(ami, sac, compte)


class TestDeuxMotsJamaisVus(unittest.TestCase):
    # Vérifié sur les mots eux-mêmes, sans passer par les sacs : début et fin de réponse compris.
    def paires(self, reponse):
        mots = [DEBUT] + re.findall(r"\w+", reponse.lower()) + [FIN]
        return set(zip(mots, mots[1:]))

    def test_deux_mots_jamais_vus_a_la_suite_ne_se_suivent_jamais(self):
        vues = set().union(*map(self.paires, lire_reponses()))
        ami = Ami(lire_reponses())
        for _ in range(3000):
            reponse = ami.repondre()
            self.assertLessEqual(self.paires(reponse), vues, reponse)


class TestDixFois(unittest.TestCase):
    # On demande dix fois « ça va ? » à 100 amis différents.
    def test_les_dix_reponses_sont_differentes_et_jamais_recitees(self):
        apprises = [mots_seuls(reponse) for reponse in lire_reponses()]
        for _ in range(100):
            ami = Ami(lire_reponses())
            dites = [mots_seuls(ami.repondre()) for _ in range(10)]
            self.assertEqual(len(set(dites)), 10)
            for dite in dites:
                self.assertFalse(any(dite in apprise for apprise in apprises), dite)


class TestLigneDeCommande(unittest.TestCase):
    def lancer(self, *arguments):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main(list(arguments))
        return sortie.getvalue().strip().splitlines()

    def test_repondre_dix_fois(self):
        lignes = self.lancer("repondre")
        self.assertEqual(len(set(lignes)), 10)
        for ligne in lignes:
            self.assertRegex(ligne, r"^Ça va \? – .")

    def test_tirages_du_premier_mot(self):
        for ligne in self.lancer("tirages", ""):
            self.assertRegex(ligne, r"^« .+ » : annoncé \d+,\d %, sorti \d+,\d %$")

    def test_erreurs_sans_trace_python(self):
        for arguments in ([], ["autre"], ["tirages"], ["tirages", "xyz"], ["repondre", "10"]):
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments)


if __name__ == "__main__":
    unittest.main()
