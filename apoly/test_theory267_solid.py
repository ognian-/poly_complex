import unittest
from fractions import Fraction

from theory267_solid import (
    build, coefficient_bound, exact_coefficient_check, inverse_coefficients,
    koszul_nilpotent_tail_check, localization_class, multiply, polynomial,
    superlinear_falsifier, unit_denominator_family_check,
)


class PolynomialLocalizationSolidTest(unittest.TestCase):
    def test_three_comparison_classes(self):
        for q in ((1,), (1,0,1), (-1,17)):
            self.assertTrue(localization_class(q)["comparison_equivalent"])
        for q in ((2,), (2,-1), (-6,2,3)):
            self.assertEqual(localization_class(q)["comparison_class"],
                             "strict_coefficient_growth_obstruction")
        for q in ((0,1), (0,0,2,3)):
            self.assertTrue(localization_class(q)["completion_zero"])

    def test_inverse_and_bound_with_integral_nonconstant_numerators(self):
        for q in ((1,0,1), (-1,4), (2,-1), (-6,5,2), (12,0,-2,3)):
            for e in range(8):
                result = exact_coefficient_check(q, e, 41, (7,-4,3,0,5))
                self.assertTrue(result["coefficient_divisibility_bound"])

    def test_explicit_nonconstant_growth_not_old_uniform_denominator(self):
        self.assertEqual(inverse_coefficients((2,-1), 12),
                         tuple(Fraction(1, 2**(j+1)) for j in range(12)))
        # One q-denominator already allows unbounded coefficient p-denominators.
        self.assertNotEqual(inverse_coefficients((2,-1), 12)[-1].denominator, 2)

    def test_superlinear_falsifier_beyond_every_checked_q_power(self):
        for q,p in (((2,-1),2), ((12,5,3),2), ((12,5,3),3), ((-27,1),3)):
            for e in range(129):
                result = superlinear_falsifier(q, e, p)
                self.assertGreater(result["witness_denominator_exponent"],
                                   result["source_denominator_exponent_at_most"])

    def test_weak_linear_bound_does_not_classify_all_series(self):
        # For q=2 the true bound is e, not the intentionally coarse e+j.
        # Satisfying the theorem's bound is only necessary, never sufficient.
        self.assertEqual(coefficient_bound((2,), 0, 12, 2), 12)
        self.assertEqual(inverse_coefficients((2,), 13)[12], 0)

    def test_fresh_unbounded_denominator_family_controls(self):
        for stages in (1,2,7,19,41):
            result = unit_denominator_family_check(stages, 41)
            self.assertTrue(result["product_inverse"])
            self.assertFalse(result["infinite_claim_inferred_from_finite_prefix"])

    def test_pro_nilpotent_tail_inverse(self):
        for a in (1,2,7,19,47):
            for rows in (1,3,a+2):
                self.assertTrue(koszul_nilpotent_tail_check(a, rows)["both_inverse_products"])

    def test_hostile_changed_constant_term_changes_answer(self):
        self.assertTrue(localization_class((1,0,7))["comparison_equivalent"])
        self.assertFalse(localization_class((2,0,7))["comparison_equivalent"])
        self.assertTrue(localization_class((0,0,7))["completion_zero"])

    def test_exact_type_and_domain_guards(self):
        for q in ((), [], [0], [0,0], [True,1], [1,0.5], "1+t", {0:1}):
            with self.assertRaises(ValueError):
                polynomial(q)
        for args in (((0,1),1,2), ((3,1),1,2), ((2,1),True,2), ((2,1),1,4)):
            with self.assertRaises(ValueError):
                superlinear_falsifier(*args)
        with self.assertRaises(ValueError):
            inverse_coefficients((0,1), 3)
        with self.assertRaises(ValueError):
            unit_denominator_family_check(True, 3)

    def test_authority_and_source_pin(self):
        result = build()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertTrue(result["proved_with_source_scoped_foundations"]
                        ["polynomial_localization_comparison_iff_unit_constant"])
        for key in ("Gamma_conservative_asserted", "native_solid_category_evaluator",
                    "E_tensor_arbitrary_module_is_ordinary_t_completion",
                    "unrestricted_tensor_limit_exchange", "hard_benchmark_discharged",
                    "discrete_completion_solid_object_identified", "lean_verified"):
            self.assertFalse(result[key])


if __name__ == "__main__":
    unittest.main()
