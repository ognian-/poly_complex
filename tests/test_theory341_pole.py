"""Independent complex Gram, tensor measure, exact series and Schur hostiles."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from math import factorial
import json
import unittest

import theory341_pole as p


def inner(u, v, w):
    return sum((a*p.heat.conjugate(b)*c for a, b, c in zip(u, v, w)), p.Gaussian())


class ActualGramTests(unittest.TestCase):
    def test_full_complex_Gram_change_of_basis_and_independent_tensor_norm(self):
        controls = [([p.Gaussian(1), p.I], [p.Gaussian(2, 1), p.Gaussian(1, -1)]),
                    ([p.Gaussian(1, 2), p.Gaussian(-1, 3), p.Gaussian(2)], [p.I, p.Gaussian(3, -2), p.Gaussian(1)])]
        for b, q in controls:
            for u in (Q(1), Q(1, 2), Q(3, 4)):
                w = [u**(j+1) for j in range(len(b))]
                h = [a+z for a, z in zip(b, q)]
                eb, eh, eq = (inner(v, v, w).real for v in (b, h, q))
                cross, bh = inner(b, q, w), inner(b, h, w)
                direct = eb*eh-p.metric.norm(bh)
                tensor_square = sum((w[i]*w[j]*p.metric.norm(b[i]*q[j]-q[i]*b[j])
                                     for i in range(len(b)) for j in range(len(b))), Q(0))
                result = p.finite_Gram(b, q, w)
                self.assertEqual(direct, eb*eq-p.metric.norm(cross))
                self.assertEqual(direct, tensor_square/2)
                self.assertEqual(result["determinant"], direct)
                self.assertEqual(result["Schur"], eq-p.metric.norm(cross)/eb)
                self.assertGreater(direct, 0)
                self.assertGreater(result["Schur"], 0)

    def test_collinear_missing_Q_and_zero_B_controls(self):
        b = [p.Gaussian(1), p.I]
        for q in ([p.Gaussian(), p.Gaussian()], [2*v for v in b]):
            result = p.finite_Gram(b, q, [Q(1), Q(1, 2)])
            self.assertEqual(result["determinant"], 0)
            self.assertFalse(result["positive_definite"])
        result = p.finite_Gram([p.Gaussian(), p.Gaussian()], b, [Q(1), Q(1)])
        self.assertIsNone(result["Schur"])
        with self.assertRaises(ValueError):
            p.finite_Gram(b, b, [Q(1), Q(0)])

    def test_positive_fixed_tensor_measure_and_mass_two(self):
        lambdas = [1, 2, 4]
        b = [p.Gaussian(1), p.I, p.Gaussian(1, -1)]
        q = [p.Gaussian(2), p.Gaussian(1), p.Gaussian(3, 2)]
        atoms = [(lambdas[i]+lambdas[j], p.metric.norm(b[i]*q[j]-q[i]*b[j]))
                 for i in range(3) for j in range(i+1, 3)]
        self.assertTrue(all(lam >= 2 and weight > 0 for lam, weight in atoms))
        for u in (Q(1), Q(1, 2), Q(3, 4)):
            result = p.finite_Gram(b, q, [u**lam for lam in lambdas])
            measure_energy = sum((weight*u**lam for lam, weight in atoms), Q(0))
            self.assertEqual(measure_energy, result["determinant"])
            for order in range(13):
                signed_derivative = sum((lam**order*weight*u**lam for lam, weight in atoms), Q(0))
                self.assertGreater(signed_derivative, 0)
        u0, u1 = Q(3, 4), Q(1, 4)
        e0 = sum((weight*u0**lam for lam, weight in atoms), Q(0))
        e1 = sum((weight*u1**lam for lam, weight in atoms), Q(0))
        self.assertLessEqual(e1/e0, (u1/u0)**2)

    def test_full_jet_product_inverse_series_two_independent_routes(self):
        for through in range(9):
            b = [Q(2)]+[Q((-1)**j, j+1) for j in range(1, through+1)]
            q = [Q(3)]+[Q(j-2, j+2) for j in range(1, through+1)]
            c = [p.Gaussian(Q(j+1, j+2), Q((-1)**j, j+3)) for j in range(through+1)]
            result = p.response_series(b, q, c, through)
            r, d, s = (result[key] for key in ("reciprocal_B", "determinant", "Schur"))
            for k in range(through+1):
                self.assertEqual(sum((b[j]*r[k-j] for j in range(k+1)), Q(0)), Q(int(k == 0)))
                cross_square = sum((c[j]*p.heat.conjugate(c[k-1-j]) for j in range(k)), p.Gaussian())
                self.assertEqual(d[k], sum((b[j]*q[k-j] for j in range(k+1)), Q(0))-cross_square.real)
                self.assertEqual(sum((b[j]*s[k-j] for j in range(k+1)), Q(0)), d[k])
            self.assertEqual(d[0], b[0]*q[0])
            self.assertEqual(s[0], q[0])
            if through:
                self.assertEqual(s[1], q[1]-p.metric.norm(c[0])/b[0])

    def test_recipe_retains_full_pairs_cross_shift_and_actual_metric(self):
        for n in (0, 1, 6, 12):
            recipe = p.full_response_recipe(n)
            self.assertEqual(recipe["B"][0]["heat_power"], -4)
            self.assertEqual(recipe["Q"][0]["heat_power"], -3)
            self.assertEqual(recipe["C_BQ"][0]["heat_power"], -3)
            for k, row in enumerate(recipe["determinant"]):
                self.assertEqual(row["heat_power"], k-7)
                self.assertEqual(len(row["EB_EQ_terms"]), k+1)
                self.assertEqual(len(row["cross_squared_terms"]), k)
            self.assertEqual(recipe["Schur"][0]["heat_power"], -3)
        result = p.receive_packet(p.fixture())["analysis"]["result"]
        self.assertEqual(result["actual_correction_normal2_receipt"]["exact_normal_order"], 2)
        self.assertGreater(Q(result["actual_correction_normal2_receipt"]["central_Q_symbol_square_over_pi_cubed"]), 0)
        self.assertIn("symbolic", result["actual_C_Q0"])
        self.assertFalse(result["cutoff_integral_or_effective_cube_supplied"])

    def test_Schur_not_signed_Ward_and_not_mass_two_decay(self):
        b, q, weights = [p.Gaussian(1), p.Gaussian()], [p.Gaussian(-1), p.Gaussian(Q(1, 2))], [Q(1), Q(1)]
        result = p.finite_Gram(b, q, weights)
        ward = 2*result["C_BQ"].real+result["EQ"]
        self.assertLess(ward, 0)
        self.assertGreater(result["Schur"], 0)
        self.assertNotEqual(ward, result["Schur"])
        # Eigenvalues1,3/2: Schur=4u^3/(1+u),u=exp(-t/2).
        # At two positive times separated by2log2 its ratio exceeds exp(-2dt).
        s0, s1 = 4*Q(1, 2)**3/(1+Q(1, 2)), 4*Q(1, 4)**3/(1+Q(1, 4))
        self.assertGreater(s1/s0, Q(1, 16))
        self.assertLessEqual(s1/s0, Q(1, 4))  # actual valid mass1 envelope

    def test_exact_ninth_derivative_Schur_hostile_independent_Taylor_quotient(self):
        for u in (Q(1), Q(3, 4), Q(1, 2)):
            coefficients = []
            for k in range(10):
                numerator = Q(4)*u*u*Q((-2)**k, factorial(k))
                correction = sum((u*Q((-1)**j, factorial(j))*coefficients[k-j] for j in range(1, k+1)), Q(0))
                coefficients.append((numerator-correction)/(1+u))
            self.assertEqual(p.Schur_hostile_derivative(9, u), factorial(9)*coefficients[9])
        hostile = p.finite_Schur_spectral_hostile()
        self.assertEqual(Q(hostile["ninth_derivative"]), Q(612313083, 40353607))
        self.assertGreater(Q(hostile["ninth_derivative"]), 0)
        self.assertTrue(hostile["positive_fixed_spectral_measure_inference_refuted"])
        self.assertFalse(hostile["actual_Abel_Schur_measure_impossible_proved"])

    def test_Mellin_poles_gamma_cancellation_and_endpoint_guards(self):
        for leading, label in ((7, "d"), (3, "s")):
            poles = p.possible_poles(leading, label)
            self.assertEqual([v["s"] for v in poles], list(range(1, leading+1)))
            self.assertEqual(sum(v["leading_pole_guaranteed"] for v in poles), 1)
            for v in poles:
                self.assertEqual(v["coefficient_index"], leading-v["s"])
        for m in range(12):
            zero_factor = (-1)**m*factorial(m)
            self.assertEqual(zero_factor, Q((-1)**m*factorial(m+1), m+1))
        result = p.receive_packet(p.fixture("tensor-Mellin"))["analysis"]["result"]
        self.assertIn("<=7", result["determinant_Mellin"]["positive_integral_endpoint"])
        self.assertIn("<=3", result["Schur_Mellin"]["positive_integral_endpoint"])
        self.assertIn("not-supplied-fixed-force", result["Schur_Mellin"]["initial_half_plane"])

    def test_strict_literal_pair_boundary_tensor_and_authority_hostiles(self):
        for field, value in (("pair", "B=H;Q=0"), ("boundary", "relative-B-absolute-H"),
                ("tensor_operator", "Fuglede-Kadison"), ("tensor_force", "heat-trace"),
                ("Schur_spectral_guard", "positive-fixed-measure"), ("full_jet", "top-only"),
                ("mass", 2), ("mass", True), ("operator", "all-Dirichlet"),
                ("forcing_transition", "cutoff-only"), ("expansion_order", True),
                ("expansion_order", -1), ("automatic_promotions", True), ("extra", 1),
                ("parameter", ["-1", "0"]), ("parameter", [True, "1/16"])):
            packet = p.fixture()
            packet[field] = value
            with self.assertRaises(ValueError, msg=field):
                p.receive_packet(packet)
        for mode in (None, True, "FK", "fixed-Schur-spectral-measure"):
            with self.assertRaises(ValueError):
                p.fixture(mode)

    def test_modes_JSON_alias_guards_and_compact_current_receipts(self):
        for mode, boundary in product(p.MODES, ("relative", "absolute")):
            packet = p.fixture(mode)
            packet["boundary"] = boundary
            frozen = deepcopy(packet)
            output = p.execute(json.loads(json.dumps(packet)))
            output["analysis"]["input"]["parameter"][0] = "0"
            self.assertEqual(packet, frozen)
            self.assertLess(len(json.dumps(output["analysis"]["result"])), 13000)
        self.assertIs(p.execute, p.receive_packet)
        self.assertIs(p.analyze, p.receive_packet)
        evidence = p.certificate()
        self.assertEqual(set(evidence["mode_summaries"]), set(p.MODES))
        self.assertLess(len(json.dumps(evidence)), 40000)


if __name__ == "__main__":
    unittest.main()
