import itertools
import random
import unittest

from aiguillages import deproteger, lire_cle, nouvelle_cle, proteger, remonter, voyager

CLE = "2BCDAF9B37822500A45538DDF20028C40D2C2980667CC8D5EF62CF0DD2242E89"
TOUS_LES_CARACTERES = "".join(chr(code) for code in range(256))


class TestVoyager(unittest.TestCase):
    # Le petit réseau du README : 3 aiguillages (le 1 et le 3 sont inversés) et 4 gares.
    def test_petit_reseau_a_la_main(self):
        gauche_gauche, gauche_droite, droite_gauche, droite_droite = 0b00, 0b10, 0b01, 0b11
        self.assertEqual(voyager([0, 1, 0, 1], gauche_gauche), 3)
        self.assertEqual(voyager([0, 1, 0, 1], gauche_droite), 2)
        self.assertEqual(voyager([0, 1, 0, 1], droite_gauche), 0)
        self.assertEqual(voyager([0, 1, 0, 1], droite_droite), 1)

    # Le train passe les aiguillages 1 et 3, qui basculent ; le 2 ne bouge pas.
    def test_les_aiguillages_traverses_basculent(self):
        reseau = [0, 1, 0, 1]
        voyager(reseau, 0b00)
        self.assertEqual(reseau, [0, 0, 0, 0])

    # On essaie les 128 réseaux de 7 aiguillages : 8 trains différents arrivent toujours dans 8 gares différentes.
    def test_tous_les_petits_reseaux(self):
        tables = set()
        for positions in itertools.product((0, 1), repeat=7):
            gares = tuple(voyager([0, *positions], consignes) for consignes in range(8))
            self.assertEqual(len(set(gares)), 8)
            tables.add(gares)
        self.assertEqual(len(tables), 128)


class TestRemonter(unittest.TestCase):
    # Le récepteur part du même réseau : il retrouve les consignes, et ses aiguillages basculent comme ceux de l'envoi.
    def test_remonter_retrouve_les_consignes(self):
        hasard = random.Random(1)
        envoi = [0] + hasard.choices((0, 1), k=255)
        reception = list(envoi)
        for _ in range(2000):
            consignes = hasard.randrange(256)
            self.assertEqual(remonter(reception, voyager(envoi, consignes)), consignes)
            self.assertEqual(reception, envoi)


class TestCle(unittest.TestCase):
    def test_nouvelle_cle_est_valide(self):
        for _ in range(1000):
            self.assertEqual(len(lire_cle(nouvelle_cle())), 256)

    # Le chiffre 5 s'écrit 0101 en binaire : les aiguillages 1 et 3 sont inversés, et tous les autres sont normaux.
    def test_lire_cle(self):
        self.assertEqual(lire_cle("5" + "0" * 63), [0, 1, 0, 1] + [0] * 252)

    def test_refuse_une_cle_mal_ecrite(self):
        for cle in ("", "2BCD", "G" * 64, "1" * 65, "8" + "0" * 63, "３" * 64):
            with self.subTest(cle=cle), self.assertRaisesRegex(ValueError, "64 chiffres"):
                lire_cle(cle)


class TestAllerRetour(unittest.TestCase):
    def test_vrai_message(self):
        message = "Ça va, Élodie ?\nRendez-vous à 18h30, 25 000 FC !"
        self.assertEqual(deproteger(proteger(message, CLE), CLE), message)

    def test_les_256_caracteres_avec_cinquante_cles(self):
        for _ in range(50):
            cle = nouvelle_cle()
            self.assertEqual(deproteger(proteger(TOUS_LES_CARACTERES, cle), cle), TOUS_LES_CARACTERES)

    def test_texte_vide(self):
        self.assertEqual(deproteger(proteger("", CLE), CLE), "")

    def test_refuse_un_caractere_hors_des_256(self):
        for texte in ("10 €", "cœur", "Salut 👋"):
            with self.subTest(texte=texte), self.assertRaisesRegex(ValueError, "256 caractères"):
                proteger(texte, CLE)
