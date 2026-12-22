import random
import unittest

from dominos import demelanger, deproteger, melanger, nouvelle_cle, pousser, proteger, relever, tourner, verifier_cle

CLE = bytes(range(1, 17))


class TestTourner(unittest.TestCase):
    def test_les_bits_qui_sortent_reviennent(self):
        self.assertEqual(tourner(0b10010110, 3), 0b10110100)

    # Tourner de n crans, puis de 8 - n crans, redonne l'octet de départ.
    def test_le_tour_complet_redonne_l_octet(self):
        for octet in range(256):
            for crans in range(8):
                self.assertEqual(tourner(tourner(octet, crans), 8 - crans), octet)


class TestPassage(unittest.TestCase):
    # L'exemple du README : un message de deux octets, avec la clé 1, 2, 3...
    def test_exemple_a_la_main(self):
        self.assertEqual(pousser(b"AA", CLE, 1), bytes([134, 19]))

    def test_relever_defait_pousser(self):
        hasard = random.Random(1)
        for longueur in range(200):
            octets, cle = hasard.randbytes(longueur), hasard.randbytes(16)
            self.assertEqual(relever(pousser(octets, cle, 2), cle, 2), octets)

    # À chaque place, les 256 octets possibles donnent 256 résultats différents.
    def test_regle_d_or(self):
        for debut in (b"", b"A", b"Bonjour"):
            self.assertEqual(len({pousser(debut + bytes([octet]), CLE, 1)[-1] for octet in range(256)}), 256)

    def test_un_octet_repete_ne_se_repete_pas(self):
        protege = pousser(b"A" * 10_000, CLE, 1)
        morceaux = {protege[debut:debut + 8] for debut in range(len(protege) - 7)}
        self.assertEqual(len(morceaux), len(protege) - 7)


class TestAllersRetours(unittest.TestCase):
    def test_demelanger_defait_melanger(self):
        hasard = random.Random(2)
        for longueur in range(200):
            octets, cle = hasard.randbytes(longueur), hasard.randbytes(16)
            self.assertEqual(demelanger(melanger(octets, cle), cle), octets)


class TestCle(unittest.TestCase):
    def test_nouvelle_cle_est_valide(self):
        verifier_cle(nouvelle_cle())
        self.assertNotEqual(nouvelle_cle(), nouvelle_cle())

    def test_refuse_une_cle_de_mauvaise_longueur(self):
        for cle in (b"", b"court", bytes(17)):
            with self.subTest(cle=cle), self.assertRaisesRegex(ValueError, "16 octets"):
                verifier_cle(cle)


class TestAllerRetour(unittest.TestCase):
    def test_texte_vide_et_emojis(self):
        for message in ("", "ok", "Ça va, Élodie ? 👋\nÀ 18h30 !"):
            octets = message.encode("utf-8")
            self.assertEqual(deproteger(proteger(octets, CLE), CLE), octets)

    # Une photo ou un son n'est qu'une suite d'octets quelconques.
    def test_n_importe_quels_octets(self):
        hasard = random.Random(3)
        for longueur in (1, 15, 16, 17, 1000, 20_000):
            octets, cle = hasard.randbytes(longueur), hasard.randbytes(16)
            self.assertEqual(deproteger(proteger(octets, cle), cle), octets)

    def test_le_meme_message_ne_donne_jamais_le_meme_resultat(self):
        self.assertEqual(len({proteger(b"ok", CLE) for _ in range(1000)}), 1000)


if __name__ == "__main__":
    unittest.main()
