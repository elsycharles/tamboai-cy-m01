import unittest
from fractions import Fraction

from ami import DEBUT, FIN, Ami, decouper

# L'exemple du README : les deux réponses se croisent sur « ça va ».
DEUX_REPONSES = ["Oui, ça va bien, merci", "Moi ça va tranquille, et toi ?"]


class TestDecouper(unittest.TestCase):
    def test_un_signe_reste_colle_au_mot_d_avant(self):
        self.assertEqual(decouper("Ça va, et toi ?"), ["ça", "va,", "et", "toi ?"])
        self.assertEqual(decouper("Super forme 💪"), ["super", "forme 💪"])

    def test_un_emoji_tout_seul_est_une_reponse(self):
        self.assertEqual(decouper("👍"), ["👍"])


class TestBilles(unittest.TestCase):
    def test_exemple_a_la_main(self):
        ami = Ami(DEUX_REPONSES)
        self.assertEqual(ami.billes[DEBUT, DEBUT], ["oui,", "moi"])
        self.assertEqual(ami.billes["ça", "va"], ["bien,", "tranquille,"])
        self.assertEqual(ami.billes["et", "toi ?"], [FIN])

    def test_proportions_annoncees(self):
        ami = Ami(["Ça va bien", "Ça va mieux", "Ça va bien"])
        self.assertEqual(ami.proportions("ça", "va"), {"bien": Fraction(2, 3), "mieux": Fraction(1, 3)})


if __name__ == "__main__":
    unittest.main()
