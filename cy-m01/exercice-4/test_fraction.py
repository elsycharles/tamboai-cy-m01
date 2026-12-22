import contextlib
import io
import random
import unittest

from fraction import P, deproteger, en_nombres, en_texte, f, inverse, main, nouvelle_cle, proteger, verifier_cle

CLE = (5, 8)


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


class TestTexteEnNombres(unittest.TestCase):
    def test_un_texte_court_donne_un_seul_nombre(self):
        self.assertEqual(en_nombres("B"), [256 + 66])

    def test_toutes_les_longueurs(self):
        hasard = random.Random(1)
        for longueur in range(100):
            texte = "".join(hasard.choices("aé€👋\n 1", k=longueur))
            self.assertEqual(en_texte(en_nombres(texte)), texte)

    # Sans le 1 ajouté devant, ces deux textes donneraient le même nombre.
    def test_les_zeros_du_debut_ne_se_perdent_pas(self):
        self.assertNotEqual(en_nombres("\x00A"), en_nombres("A"))
        self.assertEqual(en_texte(en_nombres("\x00A")), "\x00A")

    def test_les_nombres_restent_plus_petits_que_p(self):
        self.assertLess(max(en_nombres("\x7f" * 15)), P)


class TestCle(unittest.TestCase):
    def test_nouvelle_cle_est_valide(self):
        for _ in range(1000):
            verifier_cle(nouvelle_cle())

    def test_refuse_une_cle_hors_limites(self):
        for cle in ((-1, 8), (P, 8), (5, 0), (5, P // 2 + 1), (5, -8)):
            with self.subTest(cle=cle), self.assertRaisesRegex(ValueError, "d doit être entre"):
                verifier_cle(cle)

    # Sans a, les deux étages s'annulent : il ne reste qu'un décalage de 2d.
    def test_a_nul_ne_serait_qu_un_decalage(self):
        self.assertEqual({(f(x, 5, 0, 29) - x) % 29 for x in range(29)}, {10})

    # (d, a) et (d + 2/a, -a) donnent les mêmes résultats, sauf pour 3 nombres au plus : on garde une seule moitié.
    def test_les_grands_a_font_double_emploi(self):
        for d in range(29):
            for a in range(1, 15):
                jumelle = (d + 2 * inverse(a, 29), -a)
                differences = sum(f(x, d, a, 29) != f(x, *jumelle, 29) for x in range(29))
                self.assertLessEqual(differences, 3)


class TestAllerRetour(unittest.TestCase):
    def test_messages_varies(self):
        for message in ("", "A", "Bonjour Paul", "Ça va, Élodie ? 👋\nÀ 18h30 !", "Mbote na yo ! " * 50):
            with self.subTest(message=message):
                self.assertEqual(deproteger(proteger(message, CLE), CLE), message)

    def test_mille_cles_au_hasard(self):
        message = "Rendez-vous à 18h30 devant la gare"
        for _ in range(1000):
            cle = nouvelle_cle()
            self.assertEqual(deproteger(proteger(message, cle), cle), message)

    def test_deux_morceaux_identiques_donnent_deux_nombres_differents(self):
        self.assertEqual(len(set(proteger("A" * 15 * 100, CLE))), 100)

    # Avec un seul étage, une clé fausse de 1 redonnait presque tout le message.
    def test_une_cle_presque_juste_est_refusee(self):
        proteges = proteger("Rendez-vous à 18h30 devant la gare", CLE)
        for d in range(16):
            for a in range(1, 20):
                if (d, a) != CLE:
                    with self.subTest(d=d, a=a), self.assertRaisesRegex(ValueError, "clé incorrecte"):
                        deproteger(proteges, (d, a))


class TestRegleDOr(unittest.TestCase):
    # Modulo 29, on essaie toutes les clés : jamais deux nombres sur le même résultat, et le retour est exact.
    def test_toutes_les_cles_modulo_29(self):
        for d in range(29):
            for a in range(1, 15):
                resultats = [f(x, d, a, 29) for x in range(29)]
                self.assertEqual(len(set(resultats)), 29)
                self.assertEqual([f(y, -d, -a, 29) for y in resultats], list(range(29)))

    # Deux clés différentes ne sont jamais d'accord sur plus de 4 nombres : aucune clé n'en double une autre.
    def test_aucune_cle_en_double_modulo_29(self):
        fonctions = [[f(x, d, a, 29) for x in range(29)] for d in range(29) for a in range(1, 15)]
        for rang, premiere in enumerate(fonctions):
            for seconde in fonctions[:rang]:
                self.assertLessEqual(sum(y == z for y, z in zip(premiere, seconde)), 4)

    # Avec une droite a*x + b, l'écart entre deux voisins est toujours le même ; ici il change à chaque fois.
    def test_aucune_regularite_entre_voisins(self):
        resultats = [f(x, *CLE) for x in range(1000)]
        ecarts = {(suivant - precedent) % P for precedent, suivant in zip(resultats, resultats[1:])}
        self.assertEqual(len(ecarts), 999)


class TestLigneDeCommande(unittest.TestCase):
    def lancer(self, *arguments):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main(list(arguments))
        return sortie.getvalue().rstrip("\n")

    def test_proteger_puis_deproteger(self):
        cle = self.lancer("nouvelle-cle")
        proteges = self.lancer("proteger", cle, "- Ça va, Élodie ? 👋")
        self.assertEqual(self.lancer("deproteger", cle, proteges), "- Ça va, Élodie ? 👋")

    def test_exemple_du_readme(self):
        self.assertEqual(self.lancer("proteger", "5,8", "Bonjour"), "102342120815907627979079649092829916534")

    def test_erreurs_sans_trace_python(self):
        erreurs = (
            [], ["proteger", "5,8"], ["proteger", "5", "A"], ["proteger", "5,0", "A"], ["deproteger", "5,8", "x"],
        )
        for arguments in erreurs:
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments)


if __name__ == "__main__":
    unittest.main()
