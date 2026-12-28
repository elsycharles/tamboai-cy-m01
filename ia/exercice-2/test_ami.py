import unittest

from ami import decouper


class TestDecouper(unittest.TestCase):
    def test_un_signe_reste_colle_au_mot_d_avant(self):
        self.assertEqual(decouper("Ça va, et toi ?"), ["ça", "va,", "et", "toi ?"])
        self.assertEqual(decouper("Super forme 💪"), ["super", "forme 💪"])

    def test_un_emoji_tout_seul_est_une_reponse(self):
        self.assertEqual(decouper("👍"), ["👍"])


if __name__ == "__main__":
    unittest.main()
