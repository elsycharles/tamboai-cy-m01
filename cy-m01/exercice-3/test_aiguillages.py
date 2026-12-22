import contextlib
import io
import itertools
import random
import unittest
from collections import Counter

from aiguillages import deproteger, lire_cle, main, melanger, nouvelle_cle, preparer, proteger, remonter, voyager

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


class TestTrainDEssai(unittest.TestCase):
    # Sans le train d'essai, 97 % du message resterait lisible avec un seul aiguillage faux.
    def test_un_seul_aiguillage_faux_rend_le_message_illisible(self):
        protege, justes = proteger(TOUS_LES_CARACTERES, CLE), []
        for aiguillage in range(0, 255, 3):
            lu = deproteger(protege, f"{int(CLE, 16) ^ 1 << aiguillage:064X}")
            justes.append(sum(a == b for a, b in zip(lu, TOUS_LES_CARACTERES)) / 256)
        self.assertLess(sum(justes) / len(justes), 0.03)
        self.assertLess(max(justes), 0.30)

    # Sans le numéro du voyage, le train tournerait en rond avec cette clé, où tous les aiguillages sont inversés.
    def test_le_train_ne_tourne_pas_en_rond(self):
        reseau = preparer("7" + "F" * 63)
        self.assertLess(abs(sum(reseau) - 128), 40)

    # Avec 7 aiguillages, on essaie les 128 clés : au plus 8, une par gare, finissent avec le même réseau.
    def test_peu_de_cles_donnent_le_meme_reseau(self):
        reseaux = Counter()
        for positions in itertools.product((0, 1), repeat=7):
            reseau = [0, *positions]
            melanger(reseau)
            reseaux[tuple(reseau)] += 1
        self.assertLessEqual(max(reseaux.values()), 8)


class TestRegleDOr(unittest.TestCase):
    # À chaque position du message, les 256 caractères arrivent dans 256 gares différentes.
    def test_aucune_collision(self):
        reseau = preparer(CLE)
        for position in range(200):
            self.assertEqual(len({voyager(list(reseau), code) for code in range(256)}), 256)
            voyager(reseau, position)

    # Le même caractère répété 256 fois visite les 256 gares, une fois chacune.
    def test_une_lettre_repetee_ne_se_voit_pas(self):
        for caractere in ("A", " ", "é", "\x00"):
            self.assertEqual(len(set(proteger(caractere * 256, CLE))), 256)


class TestDifferenceAvecLeDecalage(unittest.TestCase):
    # Un décalage, même avec un mot-clé, ajoute le même nombre aux 256 caractères d'une position : un seul écart.
    def test_ce_n_est_pas_un_decalage(self):
        reseau = preparer(CLE)
        for position in range(100):
            ecarts = {(voyager(list(reseau), code) - code) % 256 for code in range(256)}
            self.assertGreater(len(ecarts), 100)
            voyager(reseau, position)


class TestConversations(unittest.TestCase):
    # Le même message dans 100 conversations donne 100 résultats différents, tous lisibles avec leur clé.
    def test_cent_conversations(self):
        message = "Rendez-vous à 18h30"
        cles = [nouvelle_cle() for _ in range(100)]
        proteges = [proteger(message, cle) for cle in cles]
        self.assertEqual(len(set(proteges)), 100)
        for protege, cle in zip(proteges, cles):
            self.assertEqual(deproteger(protege, cle), message)

    # Les 8 premiers chiffres peuvent être le numéro de la conversation, et les 56 autres rester secrets.
    def test_conversations_numerotees(self):
        proteges = {proteger("Rendez-vous à 18h30", f"{numero:08X}" + CLE[8:]) for numero in range(100)}
        self.assertEqual(len(proteges), 100)


class TestLigneDeCommande(unittest.TestCase):
    def lancer(self, *arguments):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main(list(arguments))
        return sortie.getvalue().rstrip("\n")

    def test_proteger_puis_deproteger(self):
        cle = self.lancer("nouvelle-cle")
        protege = self.lancer("proteger", cle, "- Ça va ?")
        self.assertEqual(self.lancer("deproteger", cle, protege), "- Ça va ?")

    def test_exemple_du_readme(self):
        self.assertEqual(self.lancer("proteger", CLE, "Ça va ?"), "DC 78 1C 9B 89 CB CE")

    def test_erreurs_sans_trace_python(self):
        erreurs = (
            [], ["proteger", CLE], ["proteger", "2B", "A"], ["proteger", CLE, "€"], ["deproteger", CLE, "xyz"],
        )
        for arguments in erreurs:
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments)


if __name__ == "__main__":
    unittest.main()
