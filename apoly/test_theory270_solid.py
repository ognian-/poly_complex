import unittest
from fractions import Fraction

from theory270_solid import (
    build, delta, divide_induced, epsilon, exchange_guard, koszul_shadow,
    matrix, overlap_degrees, polynomial_multiply,
)


class OrdinaryInputSolidExchangeTest(unittest.TestCase):
    def test_induced_relation_for_distinct_t_actions(self):
        actions = (((0,),), ((-1,),), ((2,),), ((0, 1), (0, 0)),
                   ((1, 0), (0, 1)), ((3, -2), (5, 7)))
        for a in actions:
            for degree in range(12):
                coefficients = tuple(tuple(Fraction((j+1)*(k+1)-2, j+2)
                                           for k in range(len(a)))
                                     for j in range(degree+1))
                self.assertEqual(epsilon(a, delta(a, coefficients)), (0,)*len(a))
                self.assertEqual(delta(a, coefficients)[-1], coefficients[-1])

    def test_full_polynomial_remainder_not_terminal_truncation(self):
        for a in (((0,),), ((1,),), ((2, 3), (-4, 1))):
            for degree in range(15):
                coefficients = tuple(tuple((j+1)*(k+2)-5 for k in range(len(a)))
                                     for j in range(degree+1))
                quotient, residue = divide_induced(a, coefficients)
                reconstructed = list(delta(a, quotient))
                reconstructed[0] = tuple(x+y for x, y in zip(reconstructed[0], residue))
                self.assertEqual(tuple(reconstructed), coefficients)
                self.assertEqual(residue, epsilon(a, coefficients))

    def test_delta_preimage_recovers_actual_kernel(self):
        a = ((2, 1), (-1, 3))
        for length in range(1, 14):
            source = tuple((2*j-3, j*j+1) for j in range(length))
            quotient, residue = divide_induced(a, delta(a, source))
            self.assertEqual(residue, (0, 0))
            self.assertEqual(quotient, source)

    def test_leading_coefficient_survives_even_identity_action(self):
        self.assertEqual(delta(((1,),), ((1,),)), ((-1,), (1,)))
        self.assertNotEqual(delta(((1,),), ((1,),)), ((0,),))

    def test_overlap_is_uniform_across_all_observed_degrees(self):
        for degree in (-10**9, -100, -1, 0, 1, 200, 10**9):
            actual = overlap_degrees(degree)
            self.assertEqual(actual, (degree-1, degree, degree+1))
            for q in range(degree-5, degree+6):
                self.assertEqual(q in actual, -1 <= degree-q <= 1)

    def test_koszul_nonformality_shadow_and_localization_unit(self):
        for p in (2, 3, 5, 7, 11, 101):
            result = koszul_shadow(p)
            self.assertTrue(result["koszul_composition_zero"])
            self.assertEqual(result["unit_residue_mod_p_and_t"], 1)
            self.assertEqual(result["one_plus_t_residue"], 1)
            self.assertFalse(result["native_solid_object_evaluated"])
        self.assertEqual(polynomial_multiply((2,), (0, -1)), (0, -2))

    def test_guard_does_not_promote_or_decide_completion(self):
        for family, depth in (("ordinary_derived", None), ("uniform_finite_envelope", 0),
                              ("uniform_finite_envelope", 37)):
            result = exchange_guard(family, depth)
            self.assertEqual(result["automatic_promotions"], 0)
            self.assertFalse(result["presentation_verified_by_code"])
            self.assertIn("not decided", result["completion_defect"])

    def test_unbounded_depth_or_arbitrary_solid_inputs_abstain(self):
        for depth in (None, -1, True, 0.5, "unbounded"):
            self.assertEqual(exchange_guard("uniform_finite_envelope", depth)["decision"], "abstain")
        for family in ("arbitrary_solid", "finite_sample", "nonzero_F", "growing_depth"):
            self.assertEqual(exchange_guard(family)["decision"], "abstain")

    def test_exact_types_and_shapes(self):
        for bad in (((0.1,),), ((True,),), (("1",),), [], ((1, 2),)):
            with self.assertRaises(ValueError):
                matrix(bad)
        for p in (True, 1, 4, 9, 2.0):
            with self.assertRaises(ValueError):
                koszul_shadow(p)
        with self.assertRaises(ValueError):
            divide_induced(((1,),), ())
        with self.assertRaises(ValueError):
            overlap_degrees(True)

    def test_receipt_boundaries(self):
        result = build()
        self.assertEqual(len(result["induced_module_controls"]), 4)
        self.assertFalse(result["nonzero_outer_defect_constructed"])
        self.assertFalse(result["native_solid_category_evaluator"])
        for control in result["induced_module_controls"]:
            self.assertTrue(control["epsilon_delta_zero"])
            self.assertTrue(control["exact_remainder_reconstruction"])
            self.assertTrue(control["leading_coefficient_retained"])
            self.assertFalse(control["finite_checks_prove_infinite_theorem"])


if __name__ == "__main__":
    unittest.main()
