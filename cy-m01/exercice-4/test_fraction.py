import unittest

from fraction import P, f, inverse


class TestInverse(unittest.TestCase):
    # Modulo 11 : l'inverse de 3 est 4, car 3 x 4 = 12 = 11 + 1.
    def test_table_modulo_11(self):
        self.assertEqual([inverse(x, 11) for x in range(11)], [0, 1, 6, 4, 3, 9, 2, 8, 7, 5, 10])

    def test_un_nombre_fois_son_inverse_donne_1(self):
        for x in (1, 2, 3, 1000, P // 2, P - 1):
            self.assertEqual(x * inverse(x) % P, 1)

    # Test de Lucas-Lehmer : il prouve que 2**127 - 1 est bien un nombre premier.
    def test_p_est_premier(self):
        s = 4
        for _ in range(125):
            s = (s * s - 2) % P
        self.assertEqual(s, 0)


class TestFonction(unittest.TestCase):
    # L'exemple du README, modulo 29 : 2 -> 7 -> 25 -> 4 -> 22 -> 27, puis le même chemin à l'envers.
    def test_exemple_a_la_main(self):
        self.assertEqual([2 + 5, inverse(7, 29), (8 + 25) % 29, inverse(4, 29), 5 + 22], [7, 25, 4, 22, 27])
        self.assertEqual(f(2, 5, 8, 29), 27)
        self.assertEqual(f(27, -5, -8, 29), 2)

    def test_la_meme_fonction_fait_le_retour(self):
        for x in (0, 1, P // 3, P - 5, P - 1):
            self.assertEqual(f(f(x, 5, 8), -5, -8), x)


if __name__ == "__main__":
    unittest.main()
