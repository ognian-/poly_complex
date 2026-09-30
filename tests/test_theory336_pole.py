"""Actual Abel chart/test transport and hostile spectral-domain controls."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import json
import unittest

import theory336_pole as p

G, I = p.Gaussian, p.I


class ActualAbelCoordinateTests(unittest.TestCase):
    def test_second_actual_Abel_square_has_original_metric_not_new_carrier(self):
        for parameter in (["-1", "1/16"], ["-1", "1/32"]):
            a = p.prior.gaussian(parameter)
            for sigma in (G(), G(Q(1, 64)), G(Q(1, 64), Q(1, 128))):
                t = sigma*sigma
                alpha2square = a/((a*t+1)*(t+a)*(1-t))
                actual = p.prior.metric_coefficients(a, sigma, G())
                self.assertEqual(p.prior.norm(alpha2square), actual["h2_squared"])
            self.assertEqual(a/(a*G(1)), G(1))

    def test_real_Jacobian_frame_and_metric_density_identity_all_supplied_degrees(self):
        for parameter, degree in product((["-1", "1/16"], ["-1", "1/32"]), (1, 2)):
            a = p.prior.gaussian(parameter)
            germ = p.abel_germ(a, degree)
            J = germ["J"]
            self.assertTrue(all(J[i][j].coefficients[0] == G(int(i == j))
                                for i in range(4) for j in range(4)))
            self.assertEqual(germ["density"].coefficients[0], G(1))
            # Independent first derivative: actual tau_sigma=beta*sigma.
            beta = 2*(a*a-1)/(a*a)
            self.assertEqual(J[2][0].coefficients[1], beta/2)
            self.assertEqual(J[3][0].coefficients[1], beta/(2*I))
            self.assertEqual(J[2][1].coefficients[1], I*beta/2)
            self.assertTrue(any(x.coefficients[1] != G() for row in J for x in row))
        for degree in (True, 0, 3, "2"):
            with self.assertRaises(ValueError):
                p.abel_germ(a, degree)

    def test_actual_nonlinear_map_retains_tangential_test_derivatives(self):
        a = p.prior.gaussian(p.fixture()["parameter"])
        germ = p.abel_germ(a, 1)
        x2, c = (a*a-1)/(a*a), a+1/a-1
        self.assertEqual(germ["zeta"].coefficients, (G(), G(1), G(), -c/6))
        self.assertEqual(germ["tau"].coefficients, (G(), G(), x2, G()))
        self.assertEqual((germ["zeta"]*germ["tau"]).coefficients[3], x2)
        # Real tangent monomial Re tau produces a nonzero second normal jet.
        composed = p.monomial_compose(germ["coordinates"], (0, 0, 1, 0))
        self.assertEqual(2*composed.coefficients[2], x2)
        for powers in ([0, 0, 0, 0], (True, 0, 0, 0), (4, 0, 0, 0), (-1, 0, 0, 0)):
            with self.assertRaises(ValueError):
                p.monomial_compose(germ["coordinates"], powers)


class ActualCurrentTransportTests(unittest.TestCase):
    def test_every_actual_current_preserves_highest_normal_order_and_full_adapter(self):
        for parameter, current in product((["-1", "1/16"], ["-1", "1/32"]), p.DEGREES):
            a = p.prior.gaussian(parameter)
            result = p.actual_test_jet_transport(a, current)
            self.assertTrue(result["highest_normal_order_preserved"])
            self.assertTrue(result["nonlinear_map_and_form_adapter_lower_terms_retained"])
            self.assertFalse(result["new_PV_computed_in_Abel_coordinate"])
            self.assertFalse(result["unchanged_numeric_PV_or_flat_Gamma_constants_claimed"])
            self.assertIn("not-replaced-by-point-delta", result["scope"])
            j = p.prior.prior.ORDERS[current]
            for row in result["highest_normal_test_rows"]:
                mu = row["test_derivative_multiindex"]
                self.assertEqual(sum(mu), j)
                self.assertEqual(mu[2:], [0, 0])
            self.assertEqual(result["metric_density_form_identity_checked_through_sigma_order"], 3)

    def test_tangent_rows_and_lower_jet_rows_are_not_discarded(self):
        a = p.prior.gaussian(p.fixture()["parameter"])
        for current in ("R_Q", "H_dR_Q"):
            result = p.actual_test_jet_transport(a, current)
            j = p.prior.prior.ORDERS[current]
            self.assertTrue(any(sum(row["test_derivative_multiindex"]) < j
                                for row in result["test_functional_rows"]))
            self.assertTrue(any(any(row["test_derivative_multiindex"][2:])
                                for row in result["test_functional_rows"]))
        # The actual complex-to-real orientation remains inherited.
        actual = p.prior.pole.coefficient_germs(a, G())
        h = p.prior.real_current_components(a, "H_dR_Q")
        self.assertEqual(h[((0, 1), 3)], -2*I*(-actual["A"][-4]/6))

    def test_metric_L2_force_is_explicit_not_original_coordinate_force(self):
        result = p.execute(p.fixture())["analysis"]["result"]
        self.assertFalse(result["metric_L2_forcing_is_silently_original_coefficient_force"])
        self.assertIn("M_q^-1*f", result["forcing_transport"])
        self.assertIn("d(rho)", result["cutoff_derivative_transition"])


class DirichletSpectralReceiverTests(unittest.TestCase):
    def test_modes_and_exact_boundary_counterexample_not_sampled_domain_equivalence(self):
        mode = p.spectral_mode([1, 2, 3, 4])
        self.assertEqual(mode["exact_coefficient_of_pi_squared_over_L_squared"], "15/2")
        self.assertEqual(mode["upper_first_face_normal_derivative_pi_over_L_coefficient"], "-1/2")
        self.assertTrue(mode["sine_eigenform_in_all_spectral_powers_but_not_H0_2"])
        self.assertTrue(mode["L_is_actual_positive_existence_selected_half_length_not_entered_numeric_radius"])
        self.assertTrue(mode["eigenmode_is_not_actual_current_coefficient_or_solution_evaluation"])

    def test_all_bounded_half_integer_admissions_keep_sharp_endpoint(self):
        for current, s in product(p.DEGREES, p.REGULARITIES):
            packet = p.fixture("admission")
            packet["current"], packet["s"] = current, s
            result = p.execute(packet)["analysis"]["result"]
            j = p.prior.prior.ORDERS[current]
            self.assertEqual(result["admission"]["Hminus_s_admitted"], Q(s) > j+1)
            self.assertEqual(result["spectral_heat_Mellin_integral_finite"], Q(s) > j+1)
            self.assertIn("extended-values;Tonelli", result["spectral_heat_Mellin_identity"])
            self.assertFalse(result["Gamma_continuation_or_finite_heat_modes_certify_admission"])
            if Q(s) == j+1:
                self.assertEqual(result["admission"]["tail_class"], "borderline-logarithm")
            self.assertTrue(result["genuinely_covariant_operator"])
            self.assertTrue(result["selfadjoint_positive_realization"])
            self.assertFalse(result["global_spectral_scale_equals_coordinate_H0_s"])
            self.assertIn("not-finite-modes", result["all_modes_local_membership_authority"])

    def test_fractional_and_integer_inverses_have_different_form_and_operator_domains(self):
        for current, s in (("ordinary-divisor", "3/2"), ("R_Q", "7/2"),
                           ("R_Q", "4"), ("H_dR_Q", "9/2"), ("H_dR_Q", "5")):
            packet = p.fixture()
            packet["current"], packet["s"] = current, s
            result = p.execute(packet)["analysis"]["result"]
            inverse = result["native_solution"]
            self.assertTrue(inverse["constructed_from_actual_current"])
            self.assertTrue(inverse["unique_in_declared_space"])
            self.assertIn(f"H_A^{s}", inverse["form_domain_of_A_power"])
            self.assertEqual(inverse["L2_operator_domain_of_A_power"], f"H_A^{2*Q(s)}")
            self.assertEqual(inverse["fractional_power_when_s_noninteger"], Q(s).denominator != 1)
            self.assertEqual(inverse["differential_operator_when_s_integer"], Q(s).denominator == 1)
            self.assertFalse(result["spectral_A_power_is_theory335_marked_energy_operator"])
            self.assertFalse(inverse["effective_sine_coefficients_or_solution_evaluated"])
            self.assertFalse(result["global_cycle_or_regulator_or_heat_debt_discharged"])

    def test_strict_endpoint_and_subendpoint_never_emit_solution(self):
        for current, s in (("ordinary-divisor", "1"), ("R_Q", "3"),
                           ("H_dR_Q", "4"), ("H_dR_Q", "7/2")):
            packet = p.fixture()
            packet["current"], packet["s"] = current, s
            with self.assertRaises(ValueError):
                p.execute(packet)

    def test_old_Hminus1_and_carrier_domain_cast_receivers_are_unchanged(self):
        for current in p.DEGREES:
            packet = p.fixture("old-poisson-hostile")
            packet["current"] = current
            result = p.execute(packet)["analysis"]["result"]
            self.assertTrue(result["old_Hminus1_gate_rejects_actual_current"])
            self.assertTrue(result["cross_carrier_A1_cast_and_marked_energy_to_Delta_cast_rejected"])
            self.assertFalse(result["old_Hminus1_and_A1_receivers_changed"])
            self.assertFalse(result["standing_hard_gate_discharged"])


class StrictSpectralInterfaceTests(unittest.TestCase):
    def test_actual_chart_PV_metric_star_domain_and_authority_mutations_raise(self):
        changes = {"carrier": "old-A1-irrational-Kummer", "metric": "cast335-marked-energy-to-Delta-g",
                   "coordinate": "independent-flat-coordinate", "sheet": "new-w2-square-root",
                   "rectangle_guard": "L=1/64-certified-by-central-probe",
                   "cutoff": "chi-trace1-but-nonzero-normal-derivatives",
                   "current_convention": "fresh-circular-PV-in-zeta", "forcing_pairing": "replace-marked-star-by-star-g",
                   "operator": "formal-symmetric-without-selfadjoint-domain", "form_domain": "H0^5",
                   "spectral_scale": "H_A^s-is-globally-H0^s", "automatic_promotions": False,
                   "normal_coordinate": ["1/64", "0"], "unknown": True}
        for key, value in changes.items():
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.execute(packet)

    def test_literal_regularities_modes_indices_and_actual_parameters_raise(self):
        for key, value in (("s", True), ("s", 5), ("s", "4.5"), ("s", "18/4"), ("s", "13/2"),
                           ("mode_indices", [1, 2, 3]), ("mode_indices", [True, 2, 3, 4]),
                           ("mode_indices", [0, 1, 2, 3]), ("mode_indices", [9, 1, 2, 3]),
                           ("current", "order3-label"), ("parameter", ["-1", "0"]),
                           ("parameter", ["-1", "1/4"])):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                p.execute(packet)
        for mode in (None, True, "heat", "variational"):
            with self.assertRaises(ValueError):
                p.fixture(mode)
        packet = p.fixture("old-poisson-hostile")
        packet["s"] = "5"
        with self.assertRaises(ValueError):
            p.execute(packet)

    def test_aliases_JSON_roundtrip_and_certificate_have_no_input_alias(self):
        for mode in ("admission", "spectral-inverse", "old-poisson-hostile"):
            packet = p.fixture(mode)
            original = deepcopy(packet)
            output = p.receive_packet(json.loads(json.dumps(packet)))
            self.assertEqual(output["analysis"]["result"]["output_sort"], "NativeAbelSpectralRealization")
            output["analysis"]["input"]["parameter"][0] = "0"
            output["analysis"]["result"]["spectral_mode_companion"]["indices"][0] = 8
            self.assertEqual(packet, original)
            self.assertEqual(p.fixture(mode), original)
        self.assertIs(p.analyze, p.execute)
        self.assertIs(p.receive_packet, p.execute)
        receipt = p._certificate()
        self.assertEqual(len(receipt["endpoint_and_strict_admission_pilots"]), 8)
        self.assertEqual(receipt["automatic_promotions"], 0)
        json.dumps(receipt)


if __name__ == "__main__":
    unittest.main()
