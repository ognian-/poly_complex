import unittest

from apoly.theory279_solid import (
    alpha_residue, branch_certificate, dg_certificate, jordan,
    lattice_certificate, receipt, separability_certificate,
)


class RepeatedMixedPlaceTests(unittest.TestCase):
    def assert_booleans(self, packet):
        self.assertTrue(all(v for v in packet.values() if type(v) is bool))

    def test_rank_two_corrected_lattice(self):
        self.assert_booleans(lattice_certificate(1, 5))

    def test_repeated_lattices_all_invariants(self):
        for r in range(2, 5):
            for n in range(5):
                self.assert_booleans(lattice_certificate(r, n))

    def test_naive_lattice_is_strict_for_repetitions(self):
        self.assertEqual(lattice_certificate(2, 1)["old_lattice_index"], 4)
        self.assertEqual(lattice_certificate(3, 1)["old_lattice_index"], 64)

    def test_hensel_and_integral_coordinate_change(self):
        for r in range(1, 7):
            self.assert_booleans(branch_certificate(r, 10))

    def test_roots_are_compatible(self):
        for n in range(1, 12):
            self.assertEqual(alpha_residue(n+1) % 2**n, alpha_residue(n))

    def test_simple_root_valuation(self):
        for n in range(2, 12):
            self.assertEqual(alpha_residue(n) % 4, 2)

    def test_separability_not_implicit_q2_linearity(self):
        for r, s in [(1, 1), (1, 3), (2, 2), (3, 2)]:
            self.assert_booleans(separability_certificate(r, s))

    def test_dg_composition_and_leibniz(self):
        for lengths in [(1, 1, 1), (1, 2, 3), (3, 2, 1), (3, 3, 3)]:
            self.assert_booleans(dg_certificate(*lengths))

    def test_positive_length_guards(self):
        for invalid in [0, -1]:
            with self.assertRaises(ValueError):
                jordan(invalid)
        for invalid in [True, 2.0, "2"]:
            with self.assertRaises(TypeError):
                jordan(invalid)

    def test_lattice_level_guards(self):
        with self.assertRaises(ValueError):
            lattice_certificate(2, -1)
        with self.assertRaises(TypeError):
            lattice_certificate(2, True)

    def test_precision_guards(self):
        with self.assertRaises(ValueError):
            alpha_residue(0)
        with self.assertRaises(TypeError):
            branch_certificate(2, 3.0)

    def test_receipt_honest_authority(self):
        packet = receipt()
        self.assertTrue(packet["all_pass"])
        self.assertFalse(packet["native_category_evaluated"])
        self.assertFalse(packet["infinite_claims_proved_by_finite_checks"])
        self.assertFalse(packet["scalar_dg_example_is_full_native_endomorphism_algebra"])
        self.assertEqual(packet["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
