import contextlib
import copy
import io
import random
import tempfile
import unittest
from collections import Counter
from fractions import Fraction
from pathlib import Path
from unittest import mock

from clavier import DEBUT, TOUS, apprendre, carnet_neuf, decouper, enregistrer, frequences, lire_phrases, main, ouvrir
from clavier import proposer


class TestDecouper(unittest.TestCase):
    def test_sans_majuscules_ni_ponctuation(self):
        self.assertEqual(decouper("Bonne nuit, à demain"), [["bonne", "nuit", "à", "demain"]])

    def test_une_apostrophe_ou_un_tiret_reste_dans_le_mot(self):
        self.assertEqual(decouper("J'arrive ce week-end"), [["j'arrive", "ce", "week-end"]])
        self.assertEqual(decouper("J’arrive"), [["j'arrive"]])

    def test_deux_phrases_sont_separees(self):
        self.assertEqual(decouper("Ça va ? Tu viens"), [["ça", "va"], ["tu", "viens"]])


class TestApprendre(unittest.TestCase):
    def test_exemple_a_la_main(self):
        carnet = {}
        for message in ("Bonne nuit", "Bonne journée", "Bonne nuit maman"):
            apprendre(carnet, message)
        self.assertEqual(carnet["bonne"], {"nuit": 2, "journée": 1})
        self.assertEqual(carnet["nuit"], {"maman": 1})
        self.assertEqual(carnet[DEBUT], {"bonne": 3})

    # Dans « Ça va ? Tu viens », le mot « tu » commence une phrase : il ne suit pas « va ».
    def test_un_mot_ne_suit_pas_la_phrase_d_avant(self):
        carnet = {}
        apprendre(carnet, "Ça va ? Tu viens")
        self.assertNotIn("va", carnet)
        self.assertEqual(carnet[DEBUT], {"ça": 1, "tu": 1})


class TestFrequences(unittest.TestCase):
    def test_exemple_a_la_main(self):
        carnet = {"bonne": {"nuit": 2, "journée": 1}}
        self.assertEqual(frequences(carnet, "bonne"), {"nuit": Fraction(2, 3), "journée": Fraction(1, 3)})

    # Arrondi, un tiers fait 33 %, et trois tiers feraient 99 % : les fractions exactes évitent ce piège.
    def test_trois_tiers_font_exactement_100_pour_cent(self):
        carnet = {"bonne": {"nuit": 1, "journée": 1, "idée": 1}}
        self.assertEqual(sum(frequences(carnet, "bonne").values()), 1)


class TestProposer(unittest.TestCase):
    def test_les_trois_suites_les_plus_frequentes(self):
        carnet = {"bon": {"voyage": 1, "courage": 4, "appétit": 2, "match": 3}}
        attendu = [("courage", Fraction(4, 10)), ("match", Fraction(3, 10)), ("appétit", Fraction(2, 10))]
        self.assertEqual(proposer(carnet, "bon"), attendu)

    def test_a_egalite_la_plus_recente_passe_devant(self):
        carnet = {}
        for message in ("Bon voyage", "Bon courage", "Bon appétit", "Bon courage", "Bon appétit", "Bon voyage"):
            apprendre(carnet, message)
        self.assertEqual([suite for suite, _ in proposer(carnet, "bon")], ["voyage", "appétit", "courage"])

    def test_seul_le_dernier_mot_compte(self):
        carnet = {"bon": {"courage": 1}}
        self.assertEqual(proposer(carnet, "Je te souhaite un BON"), [("courage", 1)])

    def test_debut_d_un_message_ou_d_une_phrase(self):
        carnet = {DEBUT: {"je": 1}, "va": {"bien": 1}}
        for texte in ("", "Ça va ?", "Ça va. "):
            with self.subTest(texte=texte):
                self.assertEqual(proposer(carnet, texte), [("je", 1)])


class TestMotJamaisVu(unittest.TestCase):
    def setUp(self):
        self.carnet = {}
        for message in ("Je mange", "Je dors", "Tu dors"):
            apprendre(self.carnet, message)

    def test_propose_les_mots_les_plus_frequents(self):
        self.assertEqual(self.carnet[TOUS], {"je": 2, "mange": 1, "dors": 2, "tu": 1})
        self.assertEqual([suite for suite, _ in proposer(self.carnet, "ordinateur")], ["dors", "je", "tu"])

    # « mange » finit toujours la phrase : il est connu, mais il n'a pas de page.
    def test_un_mot_qui_n_a_jamais_eu_de_suite(self):
        self.assertEqual(proposer(self.carnet, "mange"), proposer(self.carnet, "ordinateur"))

    def test_les_frequences_font_aussi_100_pour_cent(self):
        self.assertEqual(sum(frequences(self.carnet, "ordinateur").values()), 1)

    def test_n_importe_quel_texte_est_accepte(self):
        for texte in ("xyz", "12345", "👋", "???", "   ", "'", "你好", "<début>", "a" * 10_000, "\n\n", "_"):
            with self.subTest(texte=texte[:20]):
                self.assertTrue(proposer(self.carnet, texte))

    def test_un_carnet_vide_ne_propose_rien(self):
        self.assertEqual(proposer({}, "bonne"), [])


class TestPhrases(unittest.TestCase):
    def test_au_moins_200_phrases_differentes(self):
        self.assertGreaterEqual(len({str(decouper(phrase)) for phrase in lire_phrases()}), 200)

    # Le dépôt est public : aucune adresse e-mail et aucun numéro de téléphone dans les phrases.
    def test_aucune_donnee_privee(self):
        for phrase in lire_phrases():
            with self.subTest(phrase=phrase):
                self.assertNotRegex(phrase, r"@|\d([ .-]?\d){7}")

    def test_les_commentaires_et_les_lignes_vides_ne_comptent_pas(self):
        with tempfile.TemporaryDirectory() as dossier:
            fichier = Path(dossier) / "phrases.txt"
            fichier.write_text("# Exemple\n\n  Bonne nuit  \n", encoding="utf-8")
            self.assertEqual(lire_phrases(fichier), ["Bonne nuit"])

    def test_le_carnet_neuf_connait_les_phrases(self):
        carnet = carnet_neuf(["Bonne nuit", "Bonne idée"])
        self.assertEqual(carnet["bonne"], {"nuit": 1, "idée": 1})


# Les trois preuves demandées, vérifiées sur toutes les pages du carnet.
class TestPreuves(unittest.TestCase):
    def setUp(self):
        self.carnet = carnet_neuf(lire_phrases())

    def test_les_frequences_font_toujours_100_pour_cent(self):
        hasard, mots = random.Random(1), list(self.carnet[TOUS])
        for _ in range(30):
            apprendre(self.carnet, " ".join(hasard.choices(mots, k=hasard.randrange(12))))
            for mot in self.carnet:
                self.assertEqual(sum(frequences(self.carnet, mot).values()), 1)

    def test_un_mot_jamais_vu_a_trois_propositions(self):
        self.assertNotIn("xyz", self.carnet)
        self.assertEqual(len(proposer(self.carnet, "Bonjour xyz")), 3)

    def test_un_nouveau_message_change_les_propositions_de_chaque_mot(self):
        for mot in list(self.carnet[TOUS]):
            avant = proposer(self.carnet, mot)
            apprendre(self.carnet, f"{mot} nouveauté")
            self.assertNotEqual(proposer(self.carnet, mot), avant)


class TestSansToutRelire(unittest.TestCase):
    def test_un_message_change_seulement_les_pages_de_ses_mots(self):
        carnet = carnet_neuf(lire_phrases())
        avant = copy.deepcopy(carnet)
        apprendre(carnet, "Bonne nuit à tous")
        changees = {page for page in carnet if carnet[page] != avant.get(page)}
        self.assertEqual(changees, {DEBUT, TOUS, "bonne", "nuit", "à"})

    # Le carnet rempli message par message contient les mêmes bâtons qu'un recomptage complet.
    def test_le_resultat_est_le_meme_qu_en_relisant_tout(self):
        carnet, recomptage = carnet_neuf(lire_phrases()), Counter()
        for phrase in lire_phrases():
            for mots in decouper(phrase):
                recomptage.update(zip(mots, mots[1:]))
        batons = {(page, mot): nombre for page in carnet for mot, nombre in carnet[page].items()}
        self.assertEqual({paire: n for paire, n in batons.items() if paire[0] not in (DEBUT, TOUS)}, recomptage)


class TestEnregistrement(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.fichier = Path(dossier.name) / "carnet.json"

    def test_le_carnet_rouvert_fait_les_memes_propositions(self):
        carnet = ouvrir(self.fichier)
        apprendre(carnet, "Bon match ce soir")
        enregistrer(carnet, self.fichier)
        rouvert = ouvrir(self.fichier)
        for mot in carnet:
            self.assertEqual(proposer(rouvert, mot), proposer(carnet, mot))

    def test_les_phrases_de_depart_sont_lues_une_seule_fois(self):
        with mock.patch("clavier.lire_phrases", return_value=["Bonne nuit"]) as lecture:
            for _ in range(5):
                ouvrir(self.fichier)
        self.assertEqual(lecture.call_count, 1)


class TestLigneDeCommande(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.fichier = Path(dossier.name) / "carnet.json"

    def lancer(self, *arguments):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main(list(arguments), self.fichier)
        return sortie.getvalue().strip()

    def test_proposer_affiche_trois_mots_et_leur_frequence(self):
        lignes = self.lancer("proposer", "").splitlines()
        self.assertEqual(len(lignes), 3)
        for ligne in lignes:
            self.assertRegex(ligne, r"^\S+ : \d+,\d %$")

    def test_un_message_envoye_change_les_propositions(self):
        avant = self.lancer("proposer", "Bon")
        self.lancer("envoyer", "Bon match ce soir")
        self.assertNotEqual(self.lancer("proposer", "Bon"), avant)
        self.lancer("recommencer")
        self.assertEqual(self.lancer("proposer", "Bon"), avant)

    def test_erreurs_sans_trace_python(self):
        for arguments in ([], ["proposer"], ["autre", "Bon"], ["recommencer", "Bon"]):
            with self.subTest(arguments=arguments):
                self.assertRaises(SystemExit, main, arguments, self.fichier)

    def test_un_carnet_abime_est_signale_puis_remplace(self):
        self.fichier.write_text("{", encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "le carnet est abîmé"):
            self.lancer("proposer", "Bon")
        self.lancer("recommencer")
        self.assertTrue(self.lancer("proposer", "Bon"))


if __name__ == "__main__":
    unittest.main()
