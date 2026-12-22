import unittest

from tresse import TRESSE, tresser


class TestTresse(unittest.TestCase):
    def test_une_lettre_de_chaque_moitie(self):
        self.assertEqual(tresser("ABCDEF"), "DAEBFC")

    def test_alphabet_tresse(self):
        self.assertEqual(TRESSE, "NAOBPCQDRESFTGUHVIWJXKYLZM")


if __name__ == "__main__":
    unittest.main()
