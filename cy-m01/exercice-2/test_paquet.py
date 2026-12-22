import unittest

from paquet import couper, tresser


class TestPaquet(unittest.TestCase):
    def test_couper(self):
        self.assertEqual(couper("ABCDEF", 2), "CDEFAB")

    def test_tresser(self):
        self.assertEqual(tresser("ABCDEF"), "DAEBFC")


if __name__ == "__main__":
    unittest.main()
