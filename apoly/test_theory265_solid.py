import unittest

from theory265_solid import (
    DenominatorFamily, build, inherited_witness_check, inverse_coefficients,
    multiply,
)


class SolidCompletionTest(unittest.TestCase):
    def test_all_64_quotient_inverses(self):
        for n in range(1, 65):
            inverse = inverse_coefficients(n)
            self.assertEqual(multiply([1, 1], inverse, n), [1]+[0]*(n-1))
            if n > 1:
                self.assertEqual(inverse[:-1], inverse_coefficients(n-1))

    def test_localized_higher_denominator_power(self):
        for power in range(1, 9):
            polynomial = [1]
            for _ in range(power):
                polynomial = multiply(polynomial, [1, 1], power+1)
            self.assertEqual(multiply(polynomial, inverse_coefficients(32, power), 32),
                             [1]+[0]*31)

    def test_selected_nonzero_higher_witnesses_keep_shift(self):
        out = inherited_witness_check()
        self.assertEqual(out["alpha_u"]["coefficients"], [2, 6, 2, -2])
        self.assertEqual(out["beta_u"]["shift"], 3)
        self.assertEqual(out["KRI_v"]["coefficients"], [1, -1, 1, -1])
        self.assertTrue(all(any(x["coefficients"]) for x in out.values()))

    def test_global_bound_positive_control(self):
        family = DenominatorFamily(c=3)
        self.assertTrue(all(family.classification().values()))
        self.assertIsNone(family.global_falsifier(3))
        self.assertTrue(family.rejects(2, family.global_falsifier(2)))

    def test_completion_localization_strictness(self):
        family = DenominatorFamily(s=1)
        self.assertEqual(family.classification(), {
            "X_one_global_bound": False, "Y_bound_per_t_coefficient": True,
            "Z_unrestricted": True})
        for e in range(65):
            self.assertTrue(family.rejects(e, family.global_falsifier(e)))
            self.assertIsNone(family.column_falsifier(e, e))

    def test_product_localization_strictness(self):
        family = DenominatorFamily(r=1)
        self.assertFalse(family.classification()["Y_bound_per_t_coefficient"])
        for e in range(65):
            self.assertTrue(family.rejects(e, family.column_falsifier(0, e)))

    def test_every_finite_rectangle_has_a_bound_but_family_does_not(self):
        family = DenominatorFamily(r=1, s=1)
        for height, width in ((1, 1), (2, 4), (8, 16)):
            bound = height+width-2
            self.assertTrue(all((2**bound*family.coefficient(i, j)).denominator == 1
                                for i in range(height) for j in range(width)))
            self.assertTrue(family.rejects(bound, family.global_falsifier(bound)))

    def test_prime_and_exact_integer_guards(self):
        for packet in ({"p": 4}, {"p": True}, {"r": -1}, {"s": 0.5}, {"c": True}):
            with self.assertRaises(ValueError):
                DenominatorFamily(**packet)
        for n in (0, 65, True, 1.5):
            with self.assertRaises(ValueError):
                inverse_coefficients(n)

    def test_source_and_authority_boundaries(self):
        out = build()
        self.assertTrue(out["comparison"]["stationary_completed_global_sections_realization"])
        self.assertFalse(out["comparison"]["discrete_completion_solid_object_identified"])
        self.assertFalse(out["native_solid_category_evaluator"])
        self.assertFalse(out["classifiers_apply_to_arbitrary_arrays"])
        self.assertFalse(out["scalar_extension_preserves_countable_products"])
        self.assertFalse(out["lean_verified"])
        self.assertEqual(out["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
