import unittest

from comptine import ALPHABET, compter


class TestCompter(unittest.TestCase):
    # Le cercle A B C D E F, en comptant jusqu'à 5 : E sort d'abord, puis D, F, B, C et enfin A.
    def test_exemple_a_la_main(self):
        self.assertEqual(compter("ABCDEF", 5), "EDFBCA")

    def test_alphabet_avec_la_cle_243(self):
        self.assertEqual(compter(ALPHABET, 243), "IADRSGKCPWZFNELMTQXOYJBVHU")
