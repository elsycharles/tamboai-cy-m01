import contextlib
import io
import random
import unittest

from tresse import ALPHABET, LETTRES, TRESSE, deproteger, main, proteger, tresser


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


class TestRegleDOr(unittest.TestCase):
    # 52 lettres différentes donnent 52 résultats différents : jamais deux lettres sur le même X.
    def test_aucune_collision(self):
        self.assertEqual(len({proteger(lettre) for lettre in LETTRES}), 52)

    def test_aucune_lettre_ne_reste_en_place(self):
        for lettre in LETTRES:
            self.assertNotEqual(proteger(lettre), lettre)

    # Un décalage utilise un seul écart pour toutes les lettres ; la tresse utilise les 25 à la fois.
    def test_ce_n_est_pas_un_decalage(self):
        ecarts = {(TRESSE.index(lettre) - rang) % 26 for rang, lettre in enumerate(ALPHABET)}
        self.assertEqual(ecarts, set(range(1, 26)))


class TestLigneDeCommande(unittest.TestCase):
    def lancer(self, *arguments):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main(list(arguments))
        return sortie.getvalue().strip()

    def test_proteger_puis_deproteger(self):
        self.assertEqual(self.lancer("proteger", "BADGE"), "ANBQP")
        self.assertEqual(self.lancer("deproteger", "ANBQP"), "BADGE")

    def test_erreurs_sans_trace_python(self):
        for arguments in ([], ["proteger"], ["autre", "BADGE"], ["proteger", "A B"]):
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments)


if __name__ == "__main__":
    unittest.main()
