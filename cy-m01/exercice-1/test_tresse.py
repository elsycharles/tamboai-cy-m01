import random
import unittest

from tresse import LETTRES, TRESSE, deproteger, proteger, tresser


class TestTresse(unittest.TestCase):
    def test_une_lettre_de_chaque_moitie(self):
        self.assertEqual(tresser("ABCDEF"), "DAEBFC")

    def test_alphabet_tresse(self):
        self.assertEqual(TRESSE, "NAOBPCQDRESFTGUHVIWJXKYLZM")


class TestProteger(unittest.TestCase):
    def test_exemples_du_readme(self):
        self.assertEqual(proteger("BADGE"), "ANBQP")
        self.assertEqual(proteger("BABA"), "ANAN")

    def test_garde_les_majuscules_et_les_minuscules(self):
        self.assertEqual(proteger("Bonjour"), "Augeuxi")


class TestAllerRetour(unittest.TestCase):
    def test_chaque_lettre(self):
        for lettre in LETTRES:
            self.assertEqual(deproteger(proteger(lettre)), lettre)

    def test_mille_textes_au_hasard(self):
        hasard = random.Random(1)
        for _ in range(1000):
            texte = "".join(hasard.choices(LETTRES, k=hasard.randrange(200)))
            self.assertEqual(deproteger(proteger(texte)), texte)

    def test_texte_vide(self):
        self.assertEqual(deproteger(proteger("")), "")


class TestRefus(unittest.TestCase):
    def test_refuse_ce_qui_n_est_pas_une_lettre(self):
        for texte in ("DEUX MOTS", "ÉTÉ", "A1", "fin.", "ı"):
            with self.subTest(texte=texte):
                self.assertRaises(ValueError, proteger, texte)
                self.assertRaises(ValueError, deproteger, texte)

    def test_l_erreur_donne_le_caractere_et_sa_position(self):
        with self.assertRaisesRegex(ValueError, r"« 1 » \(position 3\)"):
            proteger("AB1")


if __name__ == "__main__":
    unittest.main()
