"""Finite companions only: no native receiver or infinite theorem is executed."""

import unittest

from apoly import theory282_solid as author


class Theory282SolidTests(unittest.TestCase):
    def test_guarded_free_relations_and_tensor_sign(self):
        for i in range(1, 5):
            for j in range(1, 5):
                row = author.relation_packet(i, j)
                self.assertTrue(row["free_relation_injectivity_companion"])
                self.assertTrue(row["tensor_resolution_d_squared"])
                self.assertTrue(row["wrong_tensor_sign_detected"])

    def test_contravariant_kernel_reduction(self):
        for i in range(1, 9):
            for j in range(1, 6):
                row = author.reduction_packet(i, j)
                self.assertTrue(row["t_kernel_variance"])
                self.assertTrue(row["wrong_identity_transition_detected"])

    def test_polynomial_difference_injective_into_next_degree(self):
        for degree in range(6):
            row = author.transcendental_packet(degree)
            self.assertEqual(row["rank"], (degree+1)**2)
            self.assertTrue(row["injective_with_degree_growth"])
            self.assertTrue(row["finite_truncation_hostile_detected"])

    def test_algebraic_difference_is_not_injective(self):
        row = author.quadratic_packet()
        for key, value in row.items():
            if key != "projection":
                self.assertTrue(value, key)

    def test_quadratic_growth_beats_every_supplied_affine_bound(self):
        for slope in range(9):
            for intercept in range(9):
                self.assertTrue(author.growth_packet(slope, intercept)["violates_given_affine_bound"])

    def test_literal_bounds(self):
        for bad in (True, 1.0, "1", None):
            with self.assertRaises(TypeError):
                author.positive(bad)
            with self.assertRaises(TypeError):
                author.nonnegative(bad)
        with self.assertRaises(ValueError):
            author.positive(0)
        with self.assertRaises(ValueError):
            author.nonnegative(-1)


if __name__ == "__main__":
    unittest.main()
