import unittest
from fractions import Fraction

from theory269_solid import (
    add, build, family_guard, identity, jordan, lower_escape_certificate,
    matrix, multiply, nilpotent_roos_shadow, no_uniform_nilpotence_witness,
    periodic_shift, power, rank, roos_fiber_shadow, source_review,
    stage_shadow, zero,
)


class UpperUnboundedSolidTest(unittest.TestCase):
    def test_exact_matrix_arithmetic_and_independent_rank(self):
        a = ((1, Fraction(1, 2)), (2, 3))
        inverse = ((Fraction(3, 2), Fraction(-1, 4)), (-1, Fraction(1, 2)))
        self.assertEqual(multiply(a, inverse), identity(2))
        self.assertEqual(multiply(inverse, a), identity(2))
        self.assertEqual(rank(a), 2)
        self.assertEqual(rank(((1, 2, 3), (2, 4, 6), (0, 0, 0))), 1)
        self.assertEqual(rank(zero(3)), 0)

    def test_jordan_powers_by_independent_coordinate_formula(self):
        for n in range(1, 13):
            for exponent in range(n+2):
                expected = tuple(tuple(Fraction(j == i+exponent)
                                       for j in range(n)) for i in range(n))
                self.assertEqual(power(jordan(n), exponent), expected)

    def test_periodic_nilpotence_and_both_inverse_orientations(self):
        for n, period in ((1, 1), (2, 4), (3, 3), (5, 2), (8, 2)):
            result = nilpotent_roos_shadow(n, period)
            self.assertTrue(result["left_inverse"])
            self.assertTrue(result["right_inverse"])
            self.assertTrue(result["nilpotent_shadow"]["fiber_vanishes"])
            self.assertEqual(result["identity_hostile"]["H0_fiber_kernel_dimension"], n)
            self.assertEqual(result["identity_hostile"]["H1_fiber_cokernel_dimension"], n)
            self.assertFalse(result["infinite_claim_inferred"])

    def test_periodic_hostile_cannot_be_killed_by_terminal_truncation(self):
        for period in (1, 2, 5):
            shift = periodic_shift(identity(2), period)
            self.assertEqual(power(shift, period), identity(2*period))
            self.assertNotEqual(power(shift, 7), zero(2*period))
            result = roos_fiber_shadow(shift)
            self.assertFalse(result["fiber_vanishes"])

    def test_Roos_fiber_degree_orientation(self):
        zero_map = roos_fiber_shadow(identity(3))
        self.assertEqual(zero_map["H0_fiber_kernel_dimension"], 3)
        self.assertEqual(zero_map["H1_fiber_cokernel_dimension"], 3)
        unipotent = roos_fiber_shadow(((1, 1), (0, 1)))
        self.assertEqual(unipotent["H0_fiber_kernel_dimension"], 1)
        self.assertEqual(unipotent["H1_fiber_cokernel_dimension"], 1)
        invertible = roos_fiber_shadow(((Fraction(1, 2), 0), (0, 2)))
        self.assertTrue(invertible["fiber_vanishes"])
        self.assertFalse(invertible["solid_outer_defect_evaluated"])

    def test_two_separate_lower_escape_guards(self):
        for cutoff in (-100, -1, 0, 1, 23, 10000):
            result = lower_escape_certificate(cutoff)
            self.assertGreaterEqual(result["input_lower_bound_at_first"], cutoff)
            self.assertGreaterEqual(result["output_lower_bound_at_first"], cutoff)
            self.assertEqual(result["output_E_amplitude_used"], [-1, 1])
            self.assertIsNone(result["uniform_upper_bound"])
            self.assertFalse(result["arbitrary_input_Tor_amplitude_claimed"])

    def test_every_supplied_uniform_nilpotence_bound_refuted(self):
        for exponent in range(12):
            result = no_uniform_nilpotence_witness(exponent)
            n = result["block_size"]
            actual = power(jordan(n), exponent)
            self.assertEqual(actual[0][-1], 1)
            self.assertTrue(result["power_is_nonzero"])
        large = no_uniform_nilpotence_witness(100000)
        self.assertEqual(large["output_basis_index_one_based"], 1)

    def test_genuine_positive_amplitude_and_growing_nilpotence(self):
        for m in (1, 2, 7, 101):
            result = stage_shadow(m)
            self.assertEqual(result["cohomological_amplitude"], [0, m-1])
            self.assertEqual(result["disappearing_U_rank"], sum(range(1, m+1)))
            self.assertEqual(result["largest_nilpotence_exponent_at_target"], m)
            self.assertTrue(result["stage_defect_nonzero_by_proof"])
            self.assertFalse(result["native_solid_object_computed"])

    def test_outer_exchange_and_completion_comparison_separated(self):
        good = family_guard("growing_nilpotent_defect")
        bad = family_guard("one_persistent_defect_block")
        self.assertEqual(good["outer_exchange_O"], bad["outer_exchange_O"])
        self.assertEqual(good["derived_limit_stage_D"], "zero")
        self.assertIn("nonzero", bad["derived_limit_stage_D"])
        self.assertEqual(bad["all_t_power_reductions_of_defect"], "zero")
        self.assertIsNone(good["uniform_nilpotence_bound"])
        self.assertTrue(good["actual_limit_nonzero"])

    def test_exact_type_and_shape_guards(self):
        for value in (((0.1,),), ((True,),), (("1",),), [], ((1, 0),), 1):
            with self.assertRaises(ValueError):
                matrix(value)
        for n in (True, 0, -1, 33, 2.0):
            with self.assertRaises(ValueError):
                jordan(n)
        for exponent in (True, -1, 1.0):
            with self.assertRaises(ValueError):
                no_uniform_nilpotence_witness(exponent)
        with self.assertRaises(ValueError):
            lower_escape_certificate(True)
        with self.assertRaises(ValueError):
            add(identity(1), identity(2))
        with self.assertRaises(ValueError):
            add(identity(1), identity(1), True)
        with self.assertRaises(ValueError):
            multiply(identity(1), identity(2))
        with self.assertRaises(ValueError):
            family_guard("sampled_upper_unbounded")

    def test_pins_and_explicit_nonclaims(self):
        result = build()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(result["independent_mathematical_lineages"], 1)
        for key in ("native_solid_category_evaluator", "finite_checks_prove_infinite_theorem",
                    "E_object_amplitude_implies_uniform_Tor_amplitude",
                    "arbitrary_upper_unbounded_exchange_claimed", "nonzero_outer_defect_constructed",
                    "Gamma_conservative_asserted", "hard_benchmark_discharged", "lean_verified"):
            self.assertFalse(result[key])
        review = source_review()
        self.assertTrue(review["source"]["entire_file_read_after_parent_blind_freeze_signal"])
        self.assertFalse(review["source"]["mirror_modified"])
        self.assertEqual(review["source"]["lines_read"], [1, 163])


if __name__ == "__main__":
    unittest.main()
