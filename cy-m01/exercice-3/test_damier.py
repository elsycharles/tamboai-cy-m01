import contextlib
import io
import random
import unittest

from damier import deproteger, glisser, lire_cle, main, melanger_cle, nouvelle_cle, proteger, revenir

CLE = "7C3A19E5B04D826F5E91D3A7604BF28C"
TOUS_LES_CARACTERES = "".join(chr(code) for code in range(256))


def cle_au_hasard(hasard):
    return "".join(hasard.choices("0123456789ABCDEF", k=32))


# Défait le mélange de la clé en repartant de la fin.
def demelanger_cle(chiffres):
    chiffres = list(chiffres)
    for rang in reversed(range(16 * 32)):
        precedent = chiffres[rang % 32 - 1]
        chiffres[rang % 32] = (chiffres[rang % 32] - precedent * (precedent + 1) // 2) % 16
    return chiffres


class TestDamier(unittest.TestCase):
    # Case 18 = ligne 1, colonne 2 : la ligne 1 glisse de 3 (colonne 5), puis la colonne 5 glisse de 4 (ligne 5).
    def test_glisser_a_la_main(self):
        lignes, colonnes = [0] * 16, [0] * 16
        lignes[1], colonnes[5] = 3, 4
        self.assertEqual(glisser(18, lignes, colonnes), 5 * 16 + 5)
        self.assertEqual(revenir(5 * 16 + 5, lignes, colonnes), 18)

    # Les 256 cases arrivent sur 256 cases différentes, puis reviennent toutes à leur place.
    def test_les_256_cases_reviennent(self):
        hasard = random.Random(1)
        for _ in range(200):
            lignes, colonnes = hasard.choices(range(16), k=16), hasard.choices(range(16), k=16)
            arrivees = [glisser(case, lignes, colonnes) for case in range(256)]
            self.assertEqual(len(set(arrivees)), 256)
            self.assertEqual([revenir(case, lignes, colonnes) for case in arrivees], list(range(256)))


class TestCle(unittest.TestCase):
    # Le mélange peut se défaire, donc deux clés différentes restent différentes.
    def test_le_melange_de_la_cle_se_defait(self):
        hasard = random.Random(5)
        for _ in range(200):
            chiffres = hasard.choices(range(16), k=32)
            self.assertEqual(demelanger_cle(melanger_cle(chiffres)), chiffres)

    def test_lire_cle(self):
        lignes, colonnes = lire_cle("0123456789abcdefFEDCBA9876543210")
        self.assertEqual(lignes + colonnes, melanger_cle([*range(16), *range(15, -1, -1)]))
        self.assertEqual((len(lignes), len(colonnes)), (16, 16))

    def test_nouvelle_cle_est_valide(self):
        self.assertEqual(len(nouvelle_cle()), 32)
        lire_cle(nouvelle_cle())

    def test_refuse_une_cle_mal_ecrite(self):
        for cle in ("", "7C3A", "G" * 32, "1" * 33, "３" * 32):
            with self.subTest(cle=cle), self.assertRaisesRegex(ValueError, "32 chiffres"):
                lire_cle(cle)

    def test_refuse_la_cle_nulle(self):
        with self.assertRaisesRegex(ValueError, "ne protège rien"):
            lire_cle("0" * 32)


class TestAllerRetour(unittest.TestCase):
    def test_vrai_message(self):
        message = "Ça va, Élodie ?\nRendez-vous à 18h30, 25 000 FC !"
        self.assertEqual(deproteger(proteger(message, CLE), CLE), message)

    def test_les_256_caracteres_avec_mille_cles(self):
        hasard = random.Random(2)
        for _ in range(1000):
            cle = cle_au_hasard(hasard)
            self.assertEqual(deproteger(proteger(TOUS_LES_CARACTERES, cle), cle), TOUS_LES_CARACTERES)

    def test_texte_vide(self):
        self.assertEqual(deproteger(proteger("", CLE), CLE), "")

    def test_refuse_un_caractere_hors_des_256(self):
        for texte in ("10 €", "cœur", "Salut 👋"):
            with self.subTest(texte=texte), self.assertRaisesRegex(ValueError, "256 caractères"):
                proteger(texte, CLE)


class TestRegleDOr(unittest.TestCase):
    # À chaque position, les 256 caractères donnent 256 résultats différents.
    def test_aucune_collision(self):
        for position in (0, 1, 15, 16, 255, 256, 1000):
            debut = "A" * position
            resultats = {proteger(debut + caractere, CLE)[-1] for caractere in TOUS_LES_CARACTERES}
            self.assertEqual(len(resultats), 256)

    # Le même caractère répété 256 fois ne donne jamais deux fois le même résultat.
    def test_une_lettre_repetee_ne_se_voit_pas(self):
        self.assertEqual(len(set(proteger("A" * 256, CLE))), 256)


class TestConversations(unittest.TestCase):
    # On relit la clé entière dans son damier, donc deux clés différentes ne donnent jamais le même damier.
    def test_chaque_cle_a_son_propre_damier(self):
        hasard = random.Random(3)
        for _ in range(500):
            cle = cle_au_hasard(hasard)
            lignes, colonnes = lire_cle(cle)
            relus = [None] * 32
            for case in range(256):
                depart, arrivee = divmod(case, 16), divmod(glisser(case, lignes, colonnes), 16)
                relus[depart[0]] = (arrivee[1] - depart[1]) % 16
                relus[16 + arrivee[1]] = (arrivee[0] - depart[0]) % 16
            self.assertEqual("".join(f"{chiffre:X}" for chiffre in demelanger_cle(relus)), cle)

    # Le même message dans 2 000 conversations donne 2 000 résultats différents, tous lisibles avec leur clé.
    def test_deux_mille_conversations(self):
        message = "Rendez-vous à 18h30"
        cles = [nouvelle_cle() for _ in range(2000)]
        proteges = [proteger(message, cle) for cle in cles]
        self.assertEqual(len(set(cles)), 2000)
        self.assertEqual(len(set(proteges)), 2000)
        for protege, cle in zip(proteges, cles):
            self.assertEqual(deproteger(protege, cle), message)

    # Sans le mélange de la clé, 94 % du message resterait lisible avec un seul chiffre faux.
    def test_un_seul_chiffre_faux_rend_le_message_illisible(self):
        protege = proteger(TOUS_LES_CARACTERES, CLE)
        for place in range(32):
            for chiffre in "0123456789ABCDEF".replace(CLE[place], ""):
                lu = deproteger(protege, CLE[:place] + chiffre + CLE[place + 1:])
                justes = sum(a == b for a, b in zip(lu, TOUS_LES_CARACTERES))
                self.assertLess(justes / 256, 0.10)

    # Les 8 derniers chiffres peuvent être le numéro de la conversation : chaque numéro a son damier.
    def test_conversations_numerotees(self):
        proteges = {proteger("Rendez-vous à 18h30", CLE[:24] + f"{numero:08X}") for numero in range(1000)}
        self.assertEqual(len(proteges), 1000)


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
        self.assertEqual(self.lancer("proteger", CLE, "Ça va ?"), "EB 13 3E 9B C6 11 DA")

    def test_erreurs_sans_trace_python(self):
        erreurs = (
            [], ["proteger", CLE], ["proteger", "7C", "A"], ["proteger", CLE, "€"], ["deproteger", CLE, "xyz"],
        )
        for arguments in erreurs:
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments)


if __name__ == "__main__":
    unittest.main()
