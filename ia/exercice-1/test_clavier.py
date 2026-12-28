import unittest
from fractions import Fraction

from clavier import DEBUT, apprendre, decouper, frequences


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


if __name__ == "__main__":
    unittest.main()
