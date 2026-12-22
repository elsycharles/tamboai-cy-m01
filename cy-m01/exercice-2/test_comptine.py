import contextlib
import io
import math
import random
import unittest

from comptine import ALPHABET, CLE_MAXIMALE, LETTRES, compter, deproteger, main, nouvelle_cle, preparer, proteger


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


class TestProteger(unittest.TestCase):
    def test_exemples_du_readme(self):
        self.assertEqual(proteger("BADGE", 243), "AIRKS")
        self.assertEqual(proteger("Bonjour", 243), "Alewlyq")

    def test_refuse_ce_qui_n_est_pas_une_lettre(self):
        for texte in ("DEUX MOTS", "ÉTÉ", "A1"):
            with self.subTest(texte=texte):
                self.assertRaises(ValueError, proteger, texte, 243)


class TestAllerRetour(unittest.TestCase):
    def test_mille_textes_et_mille_cles_au_hasard(self):
        hasard = random.Random(2)
        for _ in range(1000):
            cle = nouvelle_cle()
            texte = "".join(hasard.choices(LETTRES, k=hasard.randrange(200)))
            self.assertEqual(deproteger(proteger(texte, cle), cle), texte)

    def test_refuse_ce_qui_n_est_pas_une_lettre(self):
        self.assertRaises(ValueError, deproteger, "AIRKS !", 243)


class TestRegleDOr(unittest.TestCase):
    # Chaque lettre sort une seule fois du cercle : 52 lettres différentes donnent 52 résultats différents.
    def test_aucune_collision(self):
        for _ in range(1000):
            self.assertEqual(len(set(proteger(LETTRES, nouvelle_cle()))), 52)


class TestCleVoisine(unittest.TestCase):
    # Se tromper de 1 sur la clé change presque toutes les lettres.
    def test_une_cle_fausse_de_1_ne_lit_pas_le_message(self):
        hasard = random.Random(3)
        for _ in range(1000):
            cle = hasard.randrange(2, CLE_MAXIMALE)
            lu = deproteger(proteger(ALPHABET, cle), cle + 1)
            self.assertLess(sum(a == b for a, b in zip(lu, ALPHABET)), 8)


class TestPossibilites(unittest.TestCase):
    # Avec 10 lettres, on peut essayer toutes les clés : de 1 à 2 520, aucun ordre de sortie ne revient deux fois.
    def test_toutes_les_cles_avec_10_lettres(self):
        self.assertEqual(math.lcm(*range(1, 11)), 2520)
        self.assertEqual(len({compter(ALPHABET[:10], cle) for cle in range(1, 2521)}), 2520)

    def test_cinquante_mille_cles_avec_26_lettres(self):
        self.assertEqual(len({compter(ALPHABET, cle) for cle in range(2, 50_002)}), 50_000)


class TestDifferenceAvecLeDecalage(unittest.TestCase):
    # Un décalage de l'alphabet, c'est le même alphabet qui commence plus loin : BCD...ZA, CDE...AB, etc.
    def test_aucun_decalage_avec_10_lettres(self):
        cercle = ALPHABET[:10]
        decalages = {cercle[pas:] + cercle[:pas] for pas in range(10)}
        for cle in range(2, 2521):
            self.assertNotIn(compter(cercle, cle), decalages)

    # Pour décaler, chaque lettre devrait sortir juste après la précédente : la clé vaudrait 1, ou plus que le maximum.
    def test_aucun_decalage_avec_26_lettres(self):
        self.assertEqual(math.lcm(*range(1, 26)), CLE_MAXIMALE)
        decalages = {ALPHABET[pas:] + ALPHABET[:pas] for pas in range(26)}
        for cle in range(2, 20_000):
            self.assertNotIn(compter(ALPHABET, cle), decalages)


class TestLigneDeCommande(unittest.TestCase):
    def lancer(self, *arguments):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main(list(arguments))
        return sortie.getvalue().strip()

    def test_proteger_puis_deproteger(self):
        cle = self.lancer("nouvelle-cle")
        self.assertEqual(self.lancer("deproteger", cle, self.lancer("proteger", cle, "Bonjour")), "Bonjour")

    def test_exemple_du_readme(self):
        self.assertEqual(self.lancer("proteger", "243", "BADGE"), "AIRKS")
        self.assertEqual(self.lancer("deproteger", "243", "AIRKS"), "BADGE")

    def test_erreurs_sans_trace_python(self):
        erreurs = ([], ["proteger", "243"], ["autre", "243", "A"], ["proteger", "mot", "A"], ["proteger", "1", "A"])
        for arguments in erreurs:
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments)


if __name__ == "__main__":
    unittest.main()
