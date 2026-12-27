import unittest

import numpy as np

from ddpg_agent import OUNoise


class NoiseTests(unittest.TestCase):
    def test_seeded_generators_are_independent(self):
        a, b = OUNoise((2, 3), 9), OUNoise((2, 3), 9)
        for _ in range(3):
            np.testing.assert_array_equal(a.sample(), b.sample())
