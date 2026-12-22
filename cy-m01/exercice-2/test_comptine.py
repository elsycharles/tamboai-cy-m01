import unittest

from comptine import ALPHABET, CLE_MAXIMALE, compter, nouvelle_cle, preparer


class TestCompter(unittest.TestCase):
    # Le cercle A B C D E F, en comptant jusqu'à 5 : E sort d'abord, puis D, F, B, C et enfin A.
    def test_exemple_a_la_main(self):
        self.assertEqual(compter("ABCDEF", 5), "EDFBCA")

    def test_alphabet_avec_la_cle_243(self):
        self.assertEqual(compter(ALPHABET, 243), "IADRSGKCPWZFNELMTQXOYJBVHU")


class TestCle(unittest.TestCase):
    def test_nouvelle_cle_est_valide(self):
        for _ in range(1000):
            preparer(nouvelle_cle())

    def test_la_cle_1_ne_protege_rien(self):
        self.assertEqual(compter(ALPHABET, 1), ALPHABET)

    # Au-delà de la clé maximale, on retombe sur une clé plus petite, comme un décalage de 30 vaut un décalage de 4.
    def test_une_cle_trop_grande_fait_double_emploi(self):
        for cle in (2, 243, 20_261_222):
            self.assertEqual(compter(ALPHABET, CLE_MAXIMALE + cle), compter(ALPHABET, cle))

    def test_refuse_une_cle_hors_limites(self):
        for cle in (-5, 0, 1, CLE_MAXIMALE + 1):
            with self.subTest(cle=cle), self.assertRaisesRegex(ValueError, "entre 2 et 26771144400"):
                preparer(cle)
