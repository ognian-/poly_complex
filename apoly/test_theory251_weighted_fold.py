#!/usr/bin/env python3
"""Independent finite witnesses and hostile reduced-support control."""
import unittest

from theory251_weighted_fold import build, in_monomial_ideal, saturation_witness


class WeightedFoldTests(unittest.TestCase):
    def test_weighted_thickening_and_ordinary_control(self):
        row = build()["exact_witnesses"]
        self.assertTrue(row["kernel_nilpotence"]["K_nonzero"])
        self.assertTrue(row["kernel_nilpotence"]["K_squared_nonzero"])
        self.assertTrue(row["kernel_nilpotence"]["K_cubed_zero"])
        self.assertEqual(row["s_in_ordinary_saturation_power"], 1)

    def test_pure_v_powers_prove_s2_cannot_saturate(self):
        weighted = ((2, 1, 0), (3, 0, 1))
        for n in range(32):
            self.assertFalse(in_monomial_ideal((2, 0, n), weighted))
        self.assertIsNone(saturation_witness((2, 0, 0), weighted, max_power=16))
        self.assertEqual(saturation_witness((3, 0, 0), weighted), 1)

    def test_reduction_loses_cartesian_residual(self):
        weighted = ((2, 1, 0), (3, 0, 1))
        exceptional = ((1, 0, 0),)
        self.assertFalse(in_monomial_ideal((1, 0, 0), weighted))
        self.assertTrue(in_monomial_ideal((1, 0, 0), exceptional))
        self.assertIn("falsely declares", build()["exact_witnesses"]["hostile_projection"])


if __name__ == "__main__":
    unittest.main()
