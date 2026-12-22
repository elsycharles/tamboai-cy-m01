import unittest

from paquet import couper, melanger, preparer, tresser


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


class TestCle(unittest.TestCase):
    def test_refuse_une_cle_trop_courte(self):
        for cle in ("", "A", "ABC"):
            with self.subTest(cle=cle), self.assertRaisesRegex(ValueError, "au moins 4 lettres"):
                preparer(cle)

    def test_refuse_une_cle_avec_autre_chose_que_des_lettres(self):
        for cle in ("MBOTE1", "DEUX MOTS", "ÉTÉS"):
            with self.subTest(cle=cle):
                self.assertRaises(ValueError, preparer, cle)

    # Z coupe 26 cartes, donc aucune : 18 tresses de suite remettent le paquet dans l'ordre de départ.
    def test_refuse_une_cle_qui_ne_melange_rien(self):
        with self.assertRaisesRegex(ValueError, "ne protège rien"):
            preparer("Z" * 18)


if __name__ == "__main__":
    unittest.main()
