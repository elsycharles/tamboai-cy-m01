import contextlib
import io
import random
import unittest

from dominos import (
    TEMOINS, demelanger, deproteger, main, melanger, nouvelle_cle, pousser, proteger, relever, tourner, verifier_cle
)

CLE = bytes(range(1, 17))


# Compte les bits différents entre deux suites d'octets de même longueur.
def bits_differents(gauche, droite):
    return sum(bin(a ^ b).count("1") for a, b in zip(gauche, droite))


def inverser_un_bit(octets, rang):
    octets = bytearray(octets)
    octets[rang // 8] ^= 1 << rang % 8
    return bytes(octets)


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


class TestEffetDomino(unittest.TestCase):
    # Un seul bit change dans le message ou dans la clé : la moitié des bits du résultat change.
    def test_un_bit_change_la_moitie_du_resultat(self):
        hasard = random.Random(4)
        for _ in range(8):
            octets, cle = hasard.randbytes(16) + b"Rendez-vous a 18h30" + TEMOINS, hasard.randbytes(16)
            reference, total = melanger(octets, cle), 8 * len(octets)
            autres = [melanger(inverser_un_bit(octets, rang), cle) for rang in range(total)]
            autres += [melanger(octets, inverser_un_bit(cle, rang)) for rang in range(128)]
            parts = [bits_differents(reference, autre) / total for autre in autres]
            self.assertGreater(min(parts), 0.30)
            self.assertAlmostEqual(sum(parts) / len(parts), 0.50, delta=0.01)


class TestModification(unittest.TestCase):
    # Un seul octet abîmé en route, et presque tout le message devient faux à l'arrivée.
    def test_un_octet_abime_rend_tout_le_message_illisible(self):
        hasard = random.Random(6)
        for _ in range(500):
            octets, cle = hasard.randbytes(100), hasard.randbytes(16)
            protege = bytearray(melanger(octets, cle))
            protege[hasard.randrange(100)] ^= hasard.randrange(1, 256)
            faux = sum(a != b for a, b in zip(demelanger(bytes(protege), cle), octets))
            self.assertGreaterEqual(faux, 90)

    def test_un_octet_change_en_route_est_detecte(self):
        hasard = random.Random(5)
        for _ in range(2000):
            cle = hasard.randbytes(16)
            protege = bytearray(melanger(hasard.randbytes(16 + hasard.randrange(60)) + TEMOINS, cle))
            protege[hasard.randrange(len(protege))] ^= hasard.randrange(1, 256)
            with self.assertRaisesRegex(ValueError, "message modifié"):
                deproteger(bytes(protege), cle)

    def test_un_message_coupe_est_detecte(self):
        protege = proteger(b"Rendez-vous a 18h30", CLE)
        for longueur in range(len(protege)):
            with self.subTest(longueur=longueur):
                self.assertRaises(ValueError, deproteger, protege[:longueur], CLE)

    def test_une_mauvaise_cle_est_detectee(self):
        protege = proteger(b"Rendez-vous a 18h30", CLE)
        for rang in range(128):
            self.assertRaises(ValueError, deproteger, protege, inverser_un_bit(CLE, rang))


class TestLigneDeCommande(unittest.TestCase):
    def lancer(self, *arguments):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main(list(arguments))
        return sortie.getvalue().rstrip("\n")

    def test_proteger_puis_deproteger(self):
        cle = self.lancer("nouvelle-cle")
        protege = self.lancer("proteger", cle, "- Salut Paul 👋")
        self.assertEqual(self.lancer("deproteger", cle, protege), "- Salut Paul 👋")

    def test_erreurs_sans_trace_python(self):
        cle = CLE.hex()
        erreurs = (
            [], ["proteger", cle], ["proteger", "abcd", "A"], ["proteger", "xyz", "A"], ["deproteger", cle, "00"],
        )
        for arguments in erreurs:
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments)


if __name__ == "__main__":
    unittest.main()
