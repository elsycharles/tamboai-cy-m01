import random
import unittest

from damier import glisser, lire_cle, melanger_cle, nouvelle_cle, revenir


# Défait le mélange de la clé en repartant de la fin.
def demelanger_cle(chiffres):
    chiffres = list(chiffres)
    for rang in reversed(range(16 * 32)):
        precedent = chiffres[rang % 32 - 1]
        chiffres[rang % 32] = (chiffres[rang % 32] - precedent * (precedent + 1) // 2) % 16
    return chiffres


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


class TestCle(unittest.TestCase):
    # Le mélange peut se défaire, donc deux clés différentes restent différentes.
    def test_le_melange_de_la_cle_se_defait(self):
        hasard = random.Random(5)
        for _ in range(200):
            chiffres = hasard.choices(range(16), k=32)
            self.assertEqual(demelanger_cle(melanger_cle(chiffres)), chiffres)

    def test_lire_cle(self):
        lignes, colonnes = lire_cle("0123456789abcdefFEDCBA9876543210")
        self.assertEqual(lignes + colonnes, melanger_cle([*range(16), *range(15, -1, -1)]))
        self.assertEqual((len(lignes), len(colonnes)), (16, 16))

    def test_nouvelle_cle_est_valide(self):
        self.assertEqual(len(nouvelle_cle()), 32)
        lire_cle(nouvelle_cle())

    def test_refuse_une_cle_mal_ecrite(self):
        for cle in ("", "7C3A", "G" * 32, "1" * 33, "３" * 32):
            with self.subTest(cle=cle), self.assertRaisesRegex(ValueError, "32 chiffres"):
                lire_cle(cle)

    def test_refuse_la_cle_nulle(self):
        with self.assertRaisesRegex(ValueError, "ne protège rien"):
            lire_cle("0" * 32)


if __name__ == "__main__":
    unittest.main()
