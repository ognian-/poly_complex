"""Finite exact companions only; written proof owns the native assertions."""

import unittest

from apoly import theory283_solid as author


class Theory283SolidTests(unittest.TestCase):
    def test_polynomial_injectivity_without_truncating_output(self):
        for bound in range(6):
            packet = author.polynomial_packet(bound)
            self.assertTrue(all(row["full_rank"] for row in packet["polynomials"]))
            self.assertTrue(packet["truncation_hostile_detected"])
            self.assertTrue(packet["diagonal_algebraic_hostile"])

    def test_divided_difference_and_commuting_scalar_jacobi(self):
        packet = author.divided_difference_packet()
        self.assertTrue(packet["all_passed"])
        self.assertEqual(packet["polynomial_identities"], 8)
        self.assertEqual(packet["commuting_scalar_jacobi_identities"], 25)

    def test_matched_models_disagree_on_canonical_products_and_units(self):
        packets = author.hostile_packet()
        self.assertTrue(all(packet["all_passed"] for packet in packets))
        self.assertEqual(sum(p["associativity_triples"] for p in packets), 3456)
        self.assertTrue(packets[1]["commutator_nonclosure_control"])

    def test_literal_degree_guards(self):
        for bad in (True, 1.0, "1", None):
            with self.assertRaises(TypeError):
                author.literal_bound(bad)
        for bad in (-1, 6):
            with self.assertRaises(ValueError):
                author.literal_bound(bad)
        with self.assertRaises(ValueError):
            author.multiply(author.element(), author.element(), "native")

    def test_source_and_target_are_not_interchanged(self):
        q = author.element(tensor={(-1, 0): 1})
        tau = author.element({1: 1})
        expected = author.element(tensor={(0, 0): 1, (-1, 1): -1})
        for variant in ("square_zero", "constant_term_rank_one"):
            actual = author.commutator(q, tau, variant)
            self.assertEqual(actual, expected)
            self.assertNotEqual(actual, author.neg(expected))


if __name__ == "__main__":
    unittest.main()
