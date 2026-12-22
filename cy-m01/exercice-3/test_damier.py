import random
import unittest

from damier import glisser, revenir


class TestDamier(unittest.TestCase):
    # Case 18 = ligne 1, colonne 2 : la ligne 1 glisse de 3 (colonne 5), puis la colonne 5 glisse de 4 (ligne 5).
    def test_glisser_a_la_main(self):
        lignes, colonnes = [0] * 16, [0] * 16
        lignes[1], colonnes[5] = 3, 4
        self.assertEqual(glisser(18, lignes, colonnes), 5 * 16 + 5)
        self.assertEqual(revenir(5 * 16 + 5, lignes, colonnes), 18)

    # Les 256 cases arrivent sur 256 cases différentes, puis reviennent toutes à leur place.
    def test_les_256_cases_reviennent(self):
        hasard = random.Random(1)
        for _ in range(200):
            lignes, colonnes = hasard.choices(range(16), k=16), hasard.choices(range(16), k=16)
            arrivees = [glisser(case, lignes, colonnes) for case in range(256)]
            self.assertEqual(len(set(arrivees)), 256)
            self.assertEqual([revenir(case, lignes, colonnes) for case in arrivees], list(range(256)))


if __name__ == "__main__":
    unittest.main()
