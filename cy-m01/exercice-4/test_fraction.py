import unittest

from fraction import P, inverse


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


if __name__ == "__main__":
    unittest.main()
