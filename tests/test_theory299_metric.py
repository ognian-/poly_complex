import unittest
import sympy as s
from theory299_metric import (HALF, exact_real, stop_polynomial, inverse_stop,
    symbolic_identities, collision_packet, half_radius_inverse, prepare_quintic,
    signed_scale, quintic_family, quintic_lift, evidence)


class MetricConstraints(unittest.TestCase):
    def test_symbolic_elimination_and_jacobian(self):
        data = symbolic_identities()
        for key in ("norm_identity", "jacobian_identity", "half_radius_relation",
                    "missing_degree_five", "missing_degree_three"):
            self.assertEqual(data[key], 0)

    def test_exact_regular_stop(self):
        data = collision_packet(HALF, 1, -s.Rational(7, 10), HALF, 1)
        self.assertEqual(data["direction"], s.Matrix([s.Rational(3, 5), s.Rational(4, 5)]))
        self.assertEqual(data["jacobian_rank"], 3)
        self.assertEqual(data["hessian_rank"], 3)

    def test_collision_isolated_not_flex(self):
        data = collision_packet(HALF, 1, HALF, -3*HALF, 1, (1, 2, 3))
        self.assertTrue(data["repeated_root"])
        self.assertEqual(data["jacobian_rank"], 2)
        self.assertEqual(data["hessian_rank"], 2)
        self.assertFalse(data["nonlinear_flex_claimed"])
        poly = stop_polynomial(HALF, 1, HALF, -3*HALF)
        t = poly.gen
        self.assertEqual(s.expand(poly.as_expr()-t*t*(t*t-1)**2), 0)

    def test_singular_real_chart_rejected_without_nonexistence_claim(self):
        self.assertEqual(stop_polynomial(HALF, HALF, 0, -1).eval(0), 0)
        for X, Y in ((-1, 0), (0, -1)):
            self.assertEqual(X*X+Y*Y, 1)
            self.assertEqual(X+Y, -1)
        with self.assertRaisesRegex(ValueError, "singular"):
            inverse_stop(HALF, HALF, 0, -1, 0)

    def test_positive_radius_extraneous_polynomial_root(self):
        a, b = s.Rational(6, 25), -s.Rational(31, 25)
        self.assertEqual(stop_polynomial(HALF, HALF, a, b).eval(0), 0)
        self.assertEqual(HALF*HALF-a, s.Rational(1, 100))
        self.assertEqual(HALF*HALF-b, s.Rational(149, 100))
        self.assertGreater(s.Rational(37, 25)**2/2, 1)
        with self.assertRaisesRegex(ValueError, "singular"):
            inverse_stop(HALF, HALF, a, b, 0)

    def test_invalid_radii_and_nonroot_rejected(self):
        with self.assertRaises(ValueError):
            inverse_stop(HALF, 1, 1, -1, 1)
        with self.assertRaises(ValueError):
            inverse_stop(HALF, 1, 0, 0, 1)
        with self.assertRaises(ValueError):
            inverse_stop(HALF, 0, 0, 0, 1)

    def test_approximate_input_not_accepted(self):
        with self.assertRaises(ValueError):
            exact_real(0.5)
        with self.assertRaises(ValueError):
            exact_real(s.Symbol("unproved"))

    def test_energy_weight_positive_guard(self):
        with self.assertRaises(ValueError):
            collision_packet(HALF, 1, HALF, -3*HALF, 1, (1, 0, 1))

    def test_half_radius_inverse_reference(self):
        data = half_radius_inverse(-11, 11, 0, 12)
        self.assertEqual(data["scale_squared"], s.Rational(12, 11))
        self.assertEqual(data["a"], data["b"])

    def test_half_radius_scale_guards(self):
        with self.assertRaises(ValueError):
            half_radius_inverse(1, 1, 3, 1)
        with self.assertRaises(ValueError):
            half_radius_inverse(1, 1, 0, -1)

    def test_normal_form_skip_repairs_no_real_quadratic(self):
        x = s.Symbol("x", real=True)
        f = x**5+x**3+x/4+s.Rational(1, 100)
        data = prepare_quintic(f, x)
        self.assertEqual(data["mode"], "already-principal-skip")
        cubic = data["preparation_polynomial_not_required"]
        sig = next(iter(cubic.free_symbols))
        self.assertEqual(s.discriminant(cubic, sig), -s.Rational(135, 16))

    def test_generic_normal_form_needs_branch(self):
        x = s.Symbol("x", real=True)
        with self.assertRaises(ValueError):
            prepare_quintic(x**5+x*x+x+1, x)
        with self.assertRaises(ValueError):
            prepare_quintic(x**5+x*x+x+1, x, 0)

    def test_supplied_normal_form_and_recovery(self):
        x = s.Symbol("x", real=True)
        f = x**5+x**3+x*x-s.Rational(23, 10)*x+1
        data = prepare_quintic(f, x, 0)
        y = data["output_variable"]
        recovery = data["recovery"].subs(y, data["forward"])
        self.assertEqual(s.rem(recovery-x, f, x), 0)

    def test_quintic_finite_real_elimination(self):
        data = quintic_family(HALF, -s.Rational(1, 4), HALF)
        z = data["variable"]
        expected = (11875*z**5+29975*z**3+7484*z-600)/11875
        self.assertEqual(s.expand(data["polynomial"]-expected), 0)
        self.assertEqual(data["X"], -s.Rational(16, 25))
        quintic_lift(data, 0, allow_designed=True)
        with self.assertRaises(ValueError):
            quintic_lift(data, 0)

    def test_nontrivial_quintic_lift(self):
        radius = (3+4*s.sqrt(3458))/1175
        data = quintic_family(HALF, -s.Rational(1, 4), radius)
        result = quintic_lift(data, 1)
        self.assertFalse(result["designed_stop"])

    def test_quintic_chamber_and_degeneracy(self):
        with self.assertRaises(ValueError):
            quintic_family(0, 0, HALF)
        with self.assertRaises(ValueError):
            quintic_family(2, 0, HALF)
        with self.assertRaises(ValueError):
            quintic_family(HALF, -HALF, HALF)

    def test_squared_invariants_lose_sign(self):
        p, q, c = quintic_family(HALF, -s.Rational(1, 4), HALF)["coefficients"]
        self.assertEqual(c*c/p**5, (-c)**2/p**5)
        with self.assertRaisesRegex(ValueError, "signed S"):
            signed_scale((p, q, -c), (p, q, c), 1)
        self.assertEqual(signed_scale((p, q, -c), (p, q, c), -1), -1)

    def test_evidence_authority_boundary(self):
        data = evidence()
        self.assertEqual(data["automatic_promotions"], 0)
        self.assertIn("Galois characterization", data["deferred"])


if __name__ == "__main__":
    unittest.main()
