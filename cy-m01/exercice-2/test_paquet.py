import random
import unittest

from paquet import LETTRES, couper, deproteger, melanger, preparer, proteger, tresser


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


class TestAllerRetour(unittest.TestCase):
    def test_exemples_du_readme(self):
        self.assertEqual(proteger("BADGE", "MBOTE"), "EKPVT")
        self.assertEqual(proteger("Bonjour", "MBOTE"), "Ecblcji")

    def test_mille_textes_et_mille_cles_au_hasard(self):
        hasard = random.Random(2)
        for _ in range(1000):
            cle = "".join(hasard.choices(LETTRES, k=hasard.randrange(4, 20)))
            texte = "".join(hasard.choices(LETTRES, k=hasard.randrange(200)))
            self.assertEqual(deproteger(proteger(texte, cle), cle), texte)

    def test_une_autre_cle_ne_redonne_pas_le_message(self):
        self.assertNotEqual(deproteger(proteger("BADGE", "MBOTE"), "MBOKA"), "BADGE")

    def test_refuse_ce_qui_n_est_pas_une_lettre(self):
        for texte in ("DEUX MOTS", "ÉTÉ", "A1"):
            with self.subTest(texte=texte):
                self.assertRaises(ValueError, proteger, texte, "MBOTE")
                self.assertRaises(ValueError, deproteger, texte, "MBOTE")


if __name__ == "__main__":
    unittest.main()
