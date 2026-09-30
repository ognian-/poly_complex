"""Exact Fourier symbols, radial/heat identities and hostile receiver tests."""
from copy import deepcopy
from fractions import Fraction as Q
from math import factorial
import json
import unittest

import theory334_pole as p

G = p.Gaussian


class NativeSobolevAdmissionTests(unittest.TestCase):
    def test_strict_thresholds_and_all_three_borderline_logs(self):
        for current, j in p.ORDERS.items():
            for shift, wanted in ((Q(-1, 2), False), (Q(0), False), (Q(1, 2), True)):
                packet = p.fixture()
                packet["current"], packet["s"] = current, str(j+1+shift)
                result = p.analyze(packet)["analysis"]["result"]
                self.assertEqual(result["admission"]["Hminus_s_admitted"], wanted)
                self.assertEqual(result["admission"]["radial_high_frequency_power"], str(-1-2*shift))
                if shift == 0:
                    self.assertEqual(result["admission"]["tail_class"], "borderline-logarithm")
                self.assertFalse(result["finite_frequencies_certify_Sobolev_membership"])

    def test_inherited_actual_leading_coefficients_and_wedge_components(self):
        for current, degree, leading_order in (("R_Q", 1, 2), ("H_dR_Q", 2, 3)):
            packet = p.fixture()
            packet["current"] = current
            result = p.receive_packet(packet)["analysis"]["result"]
            rows = result["actual_wedge_components"]
            leading = [r for r in rows if r["sigma_delta_derivative"] == leading_order]
            self.assertEqual(len(leading), 1)
            self.assertEqual(len(leading[0]["wedge"]), degree)
            self.assertNotEqual(leading[0]["coefficient_over_pi_R0"], ["0", "0"])
            self.assertTrue(result["leading_coefficient_nonzero"])

    def test_old_Hminus1_poisson_rejects_even_orderzero_divisor(self):
        for current, j in p.ORDERS.items():
            packet = p.fixture("poisson-hostile")
            packet["current"] = current
            result = p.analyze(packet)["analysis"]["result"]
            self.assertTrue(result["old_receiver_forcing_rejected"])
            self.assertFalse(result["old_metric_and_outer_zero_trace_receiver_modified"])
            self.assertFalse(result["admission"]["Hminus_s_admitted"])
            self.assertEqual(result["old_s_equals_1_tail_class"], "borderline-logarithm" if j == 0 else "power-divergence")


class ExactFourierAndRadialTests(unittest.TestCase):
    def test_complex_derivative_symbol_sign_and_isotropic_modulus(self):
        for j in range(4):
            for x, y in ((Q(3), Q(4)), (Q(-2, 3), Q(1, 7)), (Q(0), Q(1)), (Q(0), Q(0))):
                m = G(y/2, x/2)
                self.assertEqual(p.fourier_symbol(x, y, j), m**j)
                symbol = p.fourier_symbol(x, y, j)
                self.assertEqual(symbol.real**2+symbol.imag**2, ((x*x+y*y)/4)**j)

    def test_distinct_actual_jet_orders_have_no_angular_cross_term(self):
        circle = ((Q(1), Q(0)), (Q(0), Q(1)), (Q(-1), Q(0)), (Q(0), Q(-1)))
        for j in range(4):
            for k in range(4):
                if j == k:
                    continue
                cross = G()
                for x, y in circle:
                    a, b = p.fourier_symbol(x, y, j), p.fourier_symbol(x, y, k)
                    cross += a*G(b.real, -b.imag)
                self.assertEqual(cross, G())

    def test_exact_normal_beta_gamma_integer_integrals(self):
        expected = {(0, 2): Q(1), (2, 4): Q(1, 48), (3, 5): Q(1, 256)}
        for (j, n), value in expected.items():
            self.assertEqual(p.normal_integral(j, Q(n))["exact_rational_value_over_pi"], str(value))
            for B in (Q(1, 2), Q(7), Q(13, 5)):
                actual = p.normal_integral(j, Q(n), B)["exact_rational_value_over_pi"]
                self.assertEqual(Q(actual), value/B**(n-j-1))

    def test_gamma_analytic_continuation_never_promotes_divergent_norm(self):
        for j in range(4):
            for s in (Q(j+1), Q(2*j+1, 2), Q(0)):
                with self.assertRaises(ValueError):
                    p.normal_integral(j, s)
        result = p.analyze(p.fixture())["analysis"]["result"]
        self.assertFalse(result["Gamma_ratio_analytic_continuation_is_admission"])

    def test_borderline_log_profile_has_exact_all_radius_derivative(self):
        for j in range(4):
            for B in (Q(1), Q(7, 2)):
                for R in (Q(1, 5), Q(2), Q(17)):
                    result = p.borderline_profile(j, B, R)
                    wanted = Q(2, 4**j)*R**(2*j+1)/(B+R*R)**(j+1)
                    self.assertEqual(Q(result["radial_derivative_over_pi"]), wanted)
                    self.assertTrue(result["all_radius_derivative_identity_checked"])

    def test_nonzero_trace_cutoff_preserves_leading_and_zero_trace_changes_force(self):
        for j in range(1, 4):
            constant = [G(1)]+[G()] * j
            self.assertEqual(p.cutoff_jet_transport(j, constant), {j: G(1)})
            sigma = [G(), G(1)]+[G()]*(j-1)
            self.assertEqual(p.cutoff_jet_transport(j, sigma), {j-1: G(-j)})
        # General angle-independent sufficient bound is not a proof about an
        # unentered tangential Fourier coefficient.
        result = p.leading_dominance(Q(1), [Q(2), Q(3), Q(4)], Q(64))
        self.assertTrue(result["sufficient_half_leading_survives"])


class NativeBesselAndHeatTests(unittest.TestCase):
    def test_bessel_riesz_receiver_is_new_and_strictly_admitted(self):
        result = p.analyze(p.fixture("bessel"))["analysis"]["result"]
        self.assertEqual(result["native_solution"]["operator_equation"], "(1-Delta)^s u=f in Hminus-s")
        self.assertEqual(result["native_solution"]["isometry"], "||u||_Hs=||f||_Hminus-s;Riesz inverse norm1")
        self.assertFalse(result["native_solution"]["old_Poisson_operator_or_boundary_gauge_preserved"])
        self.assertFalse(result["native_solution"]["actual_solution_function_evaluated"])
        for current, j in p.ORDERS.items():
            packet = p.fixture("bessel")
            packet["current"], packet["s"] = current, str(j+1)
            with self.assertRaises(ValueError):
                p.analyze(packet)

    def test_integer_heat_moment_recurrence_matches_gamma_normalization(self):
        for n in range(1, 9):
            for B in (Q(1), Q(7, 3), Q(113)):
                result = p.integer_heat_moment(n, B)
                self.assertEqual(Q(result["heat_moment"]), Q(factorial(n-1))/B**n)
                self.assertEqual(Q(result["normalized_multiplier"]), 1/B**n)

    def test_positive_heat_mellin_norm_keeps_small_time_boundary(self):
        for current, j in p.ORDERS.items():
            packet = p.fixture("heat")
            packet["current"], packet["s"] = current, str(j+1)
            result = p.analyze(packet)["analysis"]["result"]
            self.assertEqual(result["positive_Mellin_norm_small_time_power"], "-1")
            self.assertEqual(result["pure_jet_heat_L2_norm_squared"]["coefficient_over_inverse_pi"],
                             str(Q(factorial(j), 4**(j+1))))
            self.assertFalse(result["Hs_Bochner_heat_integral_for_actual_current"])
            self.assertFalse(result["finite_EML_or_Hodge_compiler"])
            self.assertFalse(result["finite_quadrature_claimed_exact"])

    def test_fractional_s_retains_power_and_gamma_ast_not_guessed_number(self):
        packet = p.fixture("bessel")
        packet["s"] = "9/2"
        result = p.analyze(packet)["analysis"]["result"]
        self.assertIsNone(result["Bessel_multiplier"]["exact_rational_value"])
        self.assertIsNone(result["normal_integral"]["exact_rational_value_over_pi"])
        self.assertEqual(result["normal_integral"]["Gamma_arguments"], ["4", "1/2", "9/2"])


class StrictMetricAdmissionGuards(unittest.TestCase):
    def test_changed_receiver_metric_operator_boundary_gauge_and_authority_raise(self):
        for mode, key, value in (("admission", "metric", "inherited-A1-Poisson"),
                                 ("admission", "cutoff", "normal-cutoff-vanishes-to-order4"),
                                 ("admission", "fourier_convention", "missing-half-complex-derivative"),
                                 ("admission", "sobolev_convention", "normal-real-codimension1"),
                                 ("admission", "sheet", "independent-root"),
                                 ("bessel", "operator", "-Delta_g-Dirichlet"),
                                 ("bessel", "domain_boundary_gauge", "old-H01-Omega"),
                                 ("heat", "heat_representation", "finite-EML-exact-expansion"),
                                 ("poisson-hostile", "s", "5"),
                                 ("admission", "automatic_promotions", False),
                                 ("admission", "unknown", True)):
            packet = p.fixture(mode)
            packet[key] = value
            with self.assertRaises(ValueError, msg=(mode, key)):
                p.analyze(packet)

    def test_literal_exponents_frequencies_parameters_and_modes_raise(self):
        for mode, key, value in (("admission", "s", True), ("admission", "s", "4/1"),
                                 ("admission", "s", "17"), ("admission", "current", "unprovided-cycle"),
                                 ("admission", "parameter", ["-1", "0"]),
                                 ("admission", "normal_coordinate", ["1", "0"]),
                                 ("heat", "s", "0"), ("heat", "integer_companion_order", True),
                                 ("heat", "integer_companion_order", 9),
                                 ("heat", "normal_frequency_radius", "0"),
                                 ("heat", "frequency", ["1", "2"]),
                                 ("heat", "frequency", ["17", "0", "0", "0"])):
            packet = p.fixture(mode)
            packet[key] = value
            with self.assertRaises(ValueError):
                p.analyze(packet)
        for mode in (None, True, "old-Hodge-solver"):
            with self.assertRaises(ValueError):
                p.fixture(mode)

    def test_result_no_alias_json_roundtrip_and_native_output_sort(self):
        for mode in ("admission", "bessel", "heat", "poisson-hostile"):
            packet = p.fixture(mode)
            original = deepcopy(packet)
            result = p.receive_packet(json.loads(json.dumps(packet)))
            self.assertEqual(packet, original)
            self.assertEqual(result["analysis"]["result"]["output_sort"], "NativePolarSobolev")
            result["analysis"]["input"]["parameter"][0] = "0"
            result["analysis"]["result"]["root_germ"]["R0_squared"][0] = "9"
            self.assertEqual(packet, original)
            self.assertEqual(p.fixture(mode), original)
        json.dumps(p.certificate())


if __name__ == "__main__":
    unittest.main()
