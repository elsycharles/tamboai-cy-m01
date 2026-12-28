import unittest

from clavier import decouper


class TestDecouper(unittest.TestCase):
    def test_sans_majuscules_ni_ponctuation(self):
        self.assertEqual(decouper("Bonne nuit, à demain"), [["bonne", "nuit", "à", "demain"]])

    def test_une_apostrophe_ou_un_tiret_reste_dans_le_mot(self):
        self.assertEqual(decouper("J'arrive ce week-end"), [["j'arrive", "ce", "week-end"]])
        self.assertEqual(decouper("J’arrive"), [["j'arrive"]])

    def test_deux_phrases_sont_separees(self):
        self.assertEqual(decouper("Ça va ? Tu viens"), [["ça", "va"], ["tu", "viens"]])


if __name__ == "__main__":
    unittest.main()
