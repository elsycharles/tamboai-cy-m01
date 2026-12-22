import contextlib
import io
import random
import unittest

from paquet import ALPHABET, LETTRES, couper, deproteger, main, melanger, preparer, proteger, tresser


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


class TestRegleDOr(unittest.TestCase):
    # 52 lettres différentes donnent 52 résultats différents, quelle que soit la clé.
    def test_aucune_collision(self):
        hasard = random.Random(3)
        for _ in range(1000):
            cle = "".join(hasard.choices(ALPHABET, k=8))
            self.assertEqual(len(set(proteger(LETTRES, cle))), 52)


class TestCleVoisine(unittest.TestCase):
    # Une seule lettre changée dans la clé, et les 26 lettres de l'alphabet donnent un autre résultat.
    def test_une_lettre_de_la_cle_change_tout(self):
        reference = melanger("MBOTE")
        for place in range(5):
            for lettre in ALPHABET.replace("MBOTE"[place], ""):
                voisine = melanger("MBOTE"[:place] + lettre + "MBOTE"[place + 1:])
                self.assertFalse(any(a == b for a, b in zip(reference, voisine)))


class TestNombreDePossibilites(unittest.TestCase):
    # Essaie tous les mots de 1 à 4 lettres : 475 254 mots donnent 475 254 alphabets différents.
    def test_deux_cles_ne_donnent_jamais_le_meme_alphabet(self):
        vus, paquets = set(), [ALPHABET]
        for _ in range(4):
            paquets = [tresser(couper(paquet, rang)) for paquet in paquets for rang in range(1, 27)]
            vus.update(paquets)
        self.assertEqual(len(vus), 26 + 26**2 + 26**3 + 26**4)
        self.assertNotIn(ALPHABET, vus)


class TestLigneDeCommande(unittest.TestCase):
    def lancer(self, *arguments):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main(list(arguments))
        return sortie.getvalue().strip()

    def test_proteger_puis_deproteger(self):
        self.assertEqual(self.lancer("proteger", "MBOTE", "BADGE"), "EKPVT")
        self.assertEqual(self.lancer("deproteger", "MBOTE", "EKPVT"), "BADGE")

    def test_erreurs_sans_trace_python(self):
        for arguments in ([], ["proteger", "BADGE"], ["autre", "MBOTE", "BADGE"], ["proteger", "ABC", "BADGE"]):
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments)


if __name__ == "__main__":
    unittest.main()
