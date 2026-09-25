import unittest
from fractions import Fraction

from theory268_solid import (
    build, denominator_witness, exponent, family_guard, finite_window_bound,
    gauge_shadow, linear_inverse, multiply, nonconstant_witness,
    omitted_unit_factor,
)


class ControlledOuterSolidTest(unittest.TestCase):
    def test_gauge_and_projection_coherence(self):
        for m in (1, 2, 4, 11, 19):
            for precision in (1, 2, 13, 31):
                result = gauge_shadow(m, precision)
                self.assertTrue(result["gauge_square"])
                self.assertTrue(result["two_step_projection_coherence"])
                self.assertEqual(result["amplitude"], [-(m-1), 0])
                self.assertFalse(result["infinite_claim_inferred"])

    def test_independent_linear_inverse_recurrence(self):
        for slope in (2, 3, 11, 83):
            result = linear_inverse(slope, 41)
            expected = [Fraction(1)]
            for j in range(1, 41):
                expected.append(-slope*expected[-1])
            self.assertEqual(result, tuple(expected))
            self.assertEqual(multiply((1, slope), result, 41),
                             (Fraction(1),) + (Fraction(0),)*40)

    def test_common_upper_not_common_lower_is_required(self):
        good = family_guard("negative_shift_unit_constant")
        self.assertEqual(good["uniform_upper_bound"], 0)
        self.assertIsNone(good["uniform_lower_bound"])
        self.assertEqual(good["outer_comparison"], "proved by Theorem 2")
        other = family_guard("positive_shift_unit_constant")
        self.assertIsNone(other["uniform_upper_bound"])
        self.assertFalse(other["failure_asserted"])
        self.assertIn("unresolved", other["outer_comparison"])

    def test_outer_exchange_is_not_completion_comparison(self):
        result = family_guard("prime_localized_degree_zero")
        self.assertEqual(result["outer_exchange_alpha"], "proved by Theorem 2")
        self.assertIn("fails", result["outer_comparison_theta"])

    def test_stagewise_failure_does_not_force_limit_failure(self):
        result = family_guard("zero_bond_prime_localized")
        self.assertIn("fails", result["stage_comparison"])
        self.assertIn("equivalence", result["outer_comparison_theta"])
        self.assertFalse(result["failure_asserted"])

    def test_every_supplied_global_bound_is_refuted(self):
        for p in (2, 3, 5, 17):
            for e in range(97):
                result = denominator_witness("global_to_rowwise", e, p)
                self.assertEqual(result["row"], e+1)
                self.assertEqual(result["degree"], 0)
                self.assertTrue(result["bound_refuted"])
                self.assertEqual(result["after_clearing_proposed_bound"], str(Fraction(1,p)))

    def test_every_supplied_row_bound_is_refuted(self):
        for p in (2, 7, 19):
            for e in range(97):
                result = denominator_witness("rowwise_to_coefficientwise", e, p)
                self.assertEqual(result["row"], 1)
                self.assertEqual(result["degree"], e+1)
                self.assertTrue(result["bound_refuted"])

    def test_finite_windows_cannot_certify_infinite_uniformity(self):
        for family in ("bounded", "row_growth", "degree_growth", "bilinear_growth"):
            result = finite_window_bound(family, 17, 23, 3)
            self.assertTrue(result["all_finite_coefficients_clear"])
            self.assertFalse(result["infinite_common_denominator_asserted"])
        self.assertEqual(finite_window_bound("row_growth", 17, 23)["finite_common_exponent"], 17)
        self.assertEqual(finite_window_bound("degree_growth", 17, 23)["finite_common_exponent"], 22)

    def test_nonconstant_inverse_needs_quadratic_hostile(self):
        # 1/(2-t) already has unbounded linear 2-denominators.
        inverse = tuple(Fraction(1, 2**(j+1)) for j in range(41))
        self.assertEqual(multiply((2,-1), inverse, 41),
                         (Fraction(1),)+(Fraction(0),)*40)
        for e in range(129):
            result = nonconstant_witness(e)
            self.assertGreater(result["actual_2_exponent"],
                               result["permitted_2_exponent_at_most"])
            self.assertFalse(result["constant_prime_uniform_bound_misapplied"])

    def test_no_finite_unit_factor_list_exhausts_family(self):
        for indices in ([], [1], [1,2,3], [2,9,27], [17]*4):
            result = omitted_unit_factor(indices)
            self.assertTrue(result["missing_factor"])
            self.assertNotIn(result["omitted_index"], indices)

    def test_domain_and_exact_type_guards(self):
        for args in ((True,3), (0,3), (2,False), (2,0)):
            with self.assertRaises(ValueError):
                gauge_shadow(*args)
        for p in (1,4,9,True):
            with self.assertRaises(ValueError):
                denominator_witness("global_to_rowwise", 2, p)
        for indices in ([True], [0], [-1], "1,2"):
            with self.assertRaises(ValueError):
                omitted_unit_factor(indices)
        for family in ("sampled_positive", None):
            with self.assertRaises(ValueError):
                family_guard(family)
        with self.assertRaises(ValueError):
            exponent("row_growth", 0, 1)
        with self.assertRaises(ValueError):
            nonconstant_witness(True)

    def test_source_pins_and_authority(self):
        result = build()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(len(result["new_local_proofs"]), 7)
        self.assertTrue(result["source"]["entire_file_read_after_blind_freeze"])
        for key in ("native_solid_category_evaluator",
                    "infinite_theorem_inferred_from_finite_checks",
                    "E_compact_implies_unrestricted_limit_exchange",
                    "Gamma_conservative_asserted", "upper_bound_claimed_necessary",
                    "hard_benchmark_discharged", "lean_verified"):
            self.assertFalse(result[key])


if __name__ == "__main__":
    unittest.main()
