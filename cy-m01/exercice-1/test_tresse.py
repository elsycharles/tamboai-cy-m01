import unittest

from tresse import TRESSE, proteger, tresser


class TestTresse(unittest.TestCase):
    def test_une_lettre_de_chaque_moitie(self):
        self.assertEqual(tresser("ABCDEF"), "DAEBFC")

    def test_alphabet_tresse(self):
        self.assertEqual(TRESSE, "NAOBPCQDRESFTGUHVIWJXKYLZM")


class TestProteger(unittest.TestCase):
    def test_exemples_du_readme(self):
        self.assertEqual(proteger("BADGE"), "ANBQP")
        self.assertEqual(proteger("BABA"), "ANAN")

    def test_garde_les_majuscules_et_les_minuscules(self):
        self.assertEqual(proteger("Bonjour"), "Augeuxi")


if __name__ == "__main__":
    unittest.main()
