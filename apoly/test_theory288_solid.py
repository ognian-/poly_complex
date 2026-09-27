from fractions import Fraction as F
import unittest

from theory288_solid import (
    conormal_relation, cp, cp_add, cross_tensor, differential_cocycle_controls,
    exponent, extension_controls,
    extension_t_action, hostile_controls, monoid_mul, monoid_poly,
    native_product_identity_control, normal_product_differential_control,
    positive_power, principal_member,
    principal_tower_controls, split_choice_controls,
)


class NativePrincipalAndConormalControls(unittest.TestCase):
    def test_two_chain_map_orientations(self):
        result = principal_tower_controls()
        self.assertEqual(result["chain_map_squares"], 72)
        self.assertEqual(result["quotient_Tor_degrees_0_1"], [1, 0])
        self.assertEqual(result["injection_Tor_degrees_0_1"], [0, 1])

    def test_explicit_extensions(self):
        self.assertEqual(extension_controls()["ordinary_polynomial_extension_cases"], 40)

    def test_nonsplit_length_one_example(self):
        self.assertEqual(extension_t_action((0, 1), 1, F(2, 3)), (F(2, 3), 0))
        self.assertEqual(extension_t_action((0, 1), 1, 0), (0, 0))

    def test_exact_native_product_formula(self):
        self.assertTrue(native_product_identity_control()["identity_15_checked"])

    def test_differential_cocycle_with_noncommuting_derivations(self):
        result = differential_cocycle_controls()
        self.assertEqual(result["cocycle_and_associativity_cases"], 343)
        self.assertTrue(result["noncommuting_derivations_explicitly_checked"])

    def test_actual_normal_product_differential_quotient(self):
        self.assertTrue(normal_product_differential_control()["native_normal_product_equation_26_checked"])

    def test_all_five_split_choices(self):
        result = split_choice_controls()
        self.assertEqual(result["independent_five_split_shift_cases"], 3125)
        self.assertFalse(result["conormal_quotient_evaluated"])

    def test_axes_vanish_in_cross_tensor(self):
        one, x, u = cp(((), 1)), cp((("x",), 1)), cp((("u",), 1))
        self.assertEqual(cross_tensor(one, u), {})
        self.assertEqual(cross_tensor(x, one), {})
        self.assertEqual(cross_tensor(cp_add(one, x), u), cross_tensor(x, u))

    def test_hostile_idempotent_ideal_and_nonregular_element(self):
        result = hostile_controls()
        self.assertEqual(result["idempotent_ideal_monomial_factorizations"], 90)
        self.assertEqual(result["strict_principal_witnesses"], 9)
        self.assertTrue(result["nonregular_truncated_polynomial_hostile"])

    def test_exact_rational_exponents(self):
        self.assertEqual(monoid_mul({F(1, 3): 2}, {F(1, 6): 3}), {F(1, 2): 6})
        self.assertFalse(principal_member({F(1, 2): 1}, 1))
        self.assertTrue(principal_member({}, 4))

    def test_power_guards(self):
        for value in [True, False, 0, -1, 17, 1.0, "1", None, [], {}, F(1)]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                positive_power(value)

    def test_exponent_guards(self):
        for value in [True, False, -1, F(-1, 2), 1.0, "1", None, [], {}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                exponent(value)

    def test_polynomial_and_extension_guards(self):
        for value in [[], None, {F(1): 1.0}, {F(1): True}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                monoid_poly(value)
        for vec, n, value in [((0, 1), 2, 1), ((0, 1), True, 1),
                              ((0, 1.0), 1, 1), ((0, 1), 1, 1.0)]:
            with self.subTest(vec=vec, n=n, value=value), self.assertRaises(ValueError):
                extension_t_action(vec, n, value)


if __name__ == "__main__":
    unittest.main()
