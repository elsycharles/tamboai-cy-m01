import unittest

from dominos import tourner


class TestTourner(unittest.TestCase):
    def test_les_bits_qui_sortent_reviennent(self):
        self.assertEqual(tourner(0b10010110, 3), 0b10110100)

    # Tourner de n crans, puis de 8 - n crans, redonne l'octet de départ.
    def test_le_tour_complet_redonne_l_octet(self):
        for octet in range(256):
            for crans in range(8):
                self.assertEqual(tourner(tourner(octet, crans), 8 - crans), octet)


if __name__ == "__main__":
    unittest.main()
