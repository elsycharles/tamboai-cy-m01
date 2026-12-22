import unittest

from paquet import couper, melanger, tresser


class TestPaquet(unittest.TestCase):
    def test_couper(self):
        self.assertEqual(couper("ABCDEF", 2), "CDEFAB")

    def test_tresser(self):
        self.assertEqual(tresser("ABCDEF"), "DAEBFC")

    # A coupe 1 carte : BCDEF...ZA, puis la tresse alterne les deux moitiés O...A et B...N.
    def test_melanger_avec_une_lettre(self):
        self.assertEqual(melanger("A"), "OBPCQDRESFTGUHVIWJXKYLZMAN")

    def test_melanger_avec_un_mot(self):
        self.assertEqual(melanger("MBOTE"), "KEYPTUVZQLFWNBCGMIXDJRHASO")

    def test_la_casse_de_la_cle_ne_compte_pas(self):
        self.assertEqual(melanger("mbote"), melanger("MBOTE"))


if __name__ == "__main__":
    unittest.main()
