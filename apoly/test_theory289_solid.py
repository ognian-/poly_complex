from fractions import Fraction
import unittest

from theory289_solid import (
    BASIS, ONE, R, RS, S, ZERO, add, algebraic_differential_controls, beta,
    cocycle_residual, d_sigma, d_tau, element, extension_product,
    inverse_controls, inverse_q, jacobi_obstruction_control, kernel_tensor,
    multiply, noncentral_controls, receipt, tensor_differential,
    scale, sigma, tau, theta,
)


class NativeNoncentralConormalCompanions(unittest.TestCase):
    def test_biquadratic_field_and_automorphisms(self):
        self.assertEqual(multiply(R, R), scale(ONE, 2))
        self.assertEqual(multiply(S, S), scale(ONE, 3))
        self.assertEqual(multiply(R, S), RS)
        for x in BASIS:
            self.assertEqual(sigma(sigma(x)), x)
            self.assertEqual(tau(tau(x)), x)
            self.assertEqual(sigma(tau(x)), tau(sigma(x)))
            for y in BASIS:
                self.assertEqual(sigma(multiply(x, y)),
                                 multiply(sigma(x), sigma(y)))
                self.assertEqual(tau(multiply(x, y)),
                                 multiply(tau(x), tau(y)))

    def test_noncentral_leibniz(self):
        for x in BASIS:
            for y in BASIS:
                self.assertEqual(d_sigma(multiply(x, y)),
                                 add(multiply(x, d_sigma(y)),
                                     multiply(d_sigma(x), sigma(y))))
                self.assertEqual(d_tau(multiply(x, y)),
                                 add(multiply(x, d_tau(y)),
                                     multiply(d_tau(x), tau(y))))

    def test_all_cocycle_module_and_associativity_basis_cases(self):
        result = noncentral_controls()
        self.assertEqual(result["noncentral_cocycle_basis_cases"], 64)
        self.assertEqual(result["bimodule_axiom_basis_cases"], 192)
        self.assertEqual(result["square_zero_extension_basis_associativity_cases"], 512)
        self.assertFalse(result["native_H_sum_condition_satisfied"])
        self.assertFalse(result["native_A_replaced_by_companion"])

    def test_wrong_centralization_has_exact_nonzero_failure(self):
        self.assertEqual(cocycle_residual(R, S, R), ZERO)
        self.assertEqual(cocycle_residual(R, S, R, centralize=True), scale(S, 16))
        x, y, z = (R, ZERO), (S, ZERO), (R, ZERO)
        left = extension_product(extension_product(x, y, centralize=True), z,
                                 centralize=True)
        right = extension_product(x, extension_product(y, z, centralize=True),
                                  centralize=True)
        self.assertNotEqual(left, right)

    def test_separable_algebraic_differential_survives(self):
        self.assertTrue(algebraic_differential_controls()["ordinary_field_companion_only"])
        self.assertNotEqual(d_sigma(R), ZERO)
        self.assertNotEqual(beta(R, S), ZERO)
        self.assertNotEqual(multiply(R, beta(R, S)),
                            multiply(beta(R, S), theta(R)))

    def test_square_zero_ideal_and_augmentation(self):
        for x in BASIS:
            for y in BASIS:
                self.assertEqual(extension_product((ZERO, x), (ZERO, y)),
                                 (ZERO, ZERO))
                self.assertEqual(extension_product((x, y), (y, x))[0],
                                 multiply(x, y))

    def test_jacobi_sign_and_scope(self):
        result = jacobi_obstruction_control()
        self.assertEqual(result["jacobi_ell_u_b"], -1)
        self.assertTrue(result["central_parameter_and_flatness_required"])
        self.assertFalse(result["actual_I2_equals_I3_inferred"])

    def test_explicit_inverse_and_all_balancings(self):
        result = inverse_controls()
        self.assertEqual(result["inverse_on_differential_generator_cases"], 16)
        self.assertEqual(result["T_L_middle_and_outer_balance_cases"], 256)
        self.assertFalse(result["native_conormal_computed_by_finite_test"])
        self.assertEqual(inverse_q(tensor_differential(R), tensor_differential(S)),
                         beta(R, S))

    def test_inverse_requires_both_zero_product_sums(self):
        for wrong in [None, [(ONE,)], [(ONE, ONE)], [(R, S)]]:
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                kernel_tensor(wrong)
        with self.assertRaises(ValueError):
            inverse_q([(ONE, ONE)], tensor_differential(S))
        with self.assertRaises(ValueError):
            inverse_q(tensor_differential(R), [(ONE, ONE)])

    def test_exact_inputs_only(self):
        for wrong in [None, {}, (1, 0, 0), (True, 0, 0, 0),
                      (1.0, 0, 0, 0), ("1", 0, 0, 0)]:
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                element(wrong)
        self.assertEqual(element((Fraction(1, 3), 0, 0, 0)),
                         (Fraction(1, 3), 0, 0, 0))
        for wrong in [True, 1.0, "1", None]:
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                scale(ONE, wrong)
        with self.assertRaises(ValueError):
            extension_product((ONE, ZERO), (ONE, ZERO), centralize=1)

    def test_receipt_boundaries(self):
        data = receipt()
        self.assertEqual(data["automatic_promotions"], 0)
        self.assertEqual(data["authority"], "exact-finite-companion-only")


if __name__ == "__main__":
    unittest.main()
