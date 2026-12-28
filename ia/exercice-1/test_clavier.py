import unittest
from fractions import Fraction

from clavier import DEBUT, apprendre, decouper, frequences, proposer


class TestDecouper(unittest.TestCase):
    def test_sans_majuscules_ni_ponctuation(self):
        self.assertEqual(decouper("Bonne nuit, à demain"), [["bonne", "nuit", "à", "demain"]])

    def test_une_apostrophe_ou_un_tiret_reste_dans_le_mot(self):
        self.assertEqual(decouper("J'arrive ce week-end"), [["j'arrive", "ce", "week-end"]])
        self.assertEqual(decouper("J’arrive"), [["j'arrive"]])

    def test_deux_phrases_sont_separees(self):
        self.assertEqual(decouper("Ça va ? Tu viens"), [["ça", "va"], ["tu", "viens"]])


class TestApprendre(unittest.TestCase):
    def test_exemple_a_la_main(self):
        carnet = {}
        for message in ("Bonne nuit", "Bonne journée", "Bonne nuit maman"):
            apprendre(carnet, message)
        self.assertEqual(carnet["bonne"], {"nuit": 2, "journée": 1})
        self.assertEqual(carnet["nuit"], {"maman": 1})
        self.assertEqual(carnet[DEBUT], {"bonne": 3})

    # Dans « Ça va ? Tu viens », le mot « tu » commence une phrase : il ne suit pas « va ».
    def test_un_mot_ne_suit_pas_la_phrase_d_avant(self):
        carnet = {}
        apprendre(carnet, "Ça va ? Tu viens")
        self.assertNotIn("va", carnet)
        self.assertEqual(carnet[DEBUT], {"ça": 1, "tu": 1})


class TestFrequences(unittest.TestCase):
    def test_exemple_a_la_main(self):
        carnet = {"bonne": {"nuit": 2, "journée": 1}}
        self.assertEqual(frequences(carnet, "bonne"), {"nuit": Fraction(2, 3), "journée": Fraction(1, 3)})

    # Arrondi, un tiers fait 33 %, et trois tiers feraient 99 % : les fractions exactes évitent ce piège.
    def test_trois_tiers_font_exactement_100_pour_cent(self):
        carnet = {"bonne": {"nuit": 1, "journée": 1, "idée": 1}}
        self.assertEqual(sum(frequences(carnet, "bonne").values()), 1)


class TestProposer(unittest.TestCase):
    def test_les_trois_suites_les_plus_frequentes(self):
        carnet = {"bon": {"voyage": 1, "courage": 4, "appétit": 2, "match": 3}}
        attendu = [("courage", Fraction(4, 10)), ("match", Fraction(3, 10)), ("appétit", Fraction(2, 10))]
        self.assertEqual(proposer(carnet, "bon"), attendu)

    def test_a_egalite_la_plus_recente_passe_devant(self):
        carnet = {}
        for message in ("Bon voyage", "Bon courage", "Bon appétit", "Bon courage", "Bon appétit", "Bon voyage"):
            apprendre(carnet, message)
        self.assertEqual([suite for suite, _ in proposer(carnet, "bon")], ["voyage", "appétit", "courage"])

    def test_seul_le_dernier_mot_compte(self):
        carnet = {"bon": {"courage": 1}}
        self.assertEqual(proposer(carnet, "Je te souhaite un BON"), [("courage", 1)])

    def test_debut_d_un_message_ou_d_une_phrase(self):
        carnet = {DEBUT: {"je": 1}, "va": {"bien": 1}}
        for texte in ("", "Ça va ?", "Ça va. "):
            with self.subTest(texte=texte):
                self.assertEqual(proposer(carnet, texte), [("je", 1)])


if __name__ == "__main__":
    unittest.main()
