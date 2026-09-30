"""Exact Abel metric/germ transport and hostile integer receiver controls."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import json
import unittest

import theory335_pole as p

G = p.Gaussian


class ActualAbelMetricTests(unittest.TestCase):
    def test_branch_cancellation_matches_raw_elliptic_metric_off_divisor(self):
        for parameter in (("-1", "1/16"), ("-1", "1/32")):
            a = p.gaussian(list(parameter))
            for sigma in (G(Q(1, 64)), G(Q(1, 64), Q(1, 128))):
                t = sigma*sigma
                y = (t+a)/(a*t+1)
                dy = 2*sigma*(1-a*a)/(a*t+1)**2
                # The metric normalization on the second Abel factor has
                # squared value |a|²/(16|a+1|²). No numerical sqrt is used.
                raw_squared = p.norm(a)/(16*p.norm(a+1))*p.norm(dy)**2/p.norm(p.pole.F(a, y))
                cancelled = p.metric_coefficients(a, sigma, G())["h2_squared"]
                self.assertEqual(raw_squared, cancelled)
            central = p.metric_coefficients(a, G(), G())
            self.assertEqual((central["h1_squared"], central["h2_squared"], central["b"]), (Q(1), Q(1), G()))

    def test_real_metric_density_inverse_and_shear_bounds(self):
        for h1, h2, b in product((Q(1, 2), Q(1), Q(2)), (Q(1, 2), Q(2)),
                                 (G(), G(Q(1, 2)), G(Q(3, 10), Q(2, 5)))):
            matrix, inverse, density = p.real_metric_from_weights(h1, h2, b)
            self.assertEqual(p.determinant(matrix), density*density)
            for v in ((Q(1), Q(2), Q(-3), Q(4)), (Q(0), Q(1), Q(1), Q(0))):
                size = sum(x*x for x in v)
                for m in (matrix, inverse):
                    energy = sum(v[i]*m[i][j]*v[j] for i in range(4) for j in range(4))
                    self.assertLessEqual(p.LOW*size, energy)
                    self.assertLessEqual(energy, p.HIGH*size)
        with self.assertRaises(ValueError):
            p.real_metric_from_weights(Q(0), Q(1), G())

    def test_probe_preserves_algebraic_square_root_not_guessing(self):
        packet = p.fixture("admission")
        packet["metric_probe"]["sigma"] = ["1/64", "1/128"]
        result = p.analyze(packet)["analysis"]["result"]["metric_probe"]
        self.assertFalse(result["finite_probe_certifies_uniform_bounds_or_chart_inclusion"])
        self.assertIsNone(result["h2_exact_rational_if_available"])
        self.assertIsNone(result["exact_rational_metric_if_available"])
        self.assertEqual(p.exact_sqrt(Q(9, 16)), Q(3, 4))
        self.assertIsNone(p.exact_sqrt(Q(2)))


class NativeAdjointAndJetTests(unittest.TestCase):
    def test_form_density_sigma_derivative_matches_independent_real_germ(self):
        for parameter in (["-1", "1/16"], ["-1", "1/32"]):
            a = p.gaussian(parameter)
            for degree in (1, 2):
                axes, jets = p.normal_density_jets(a, degree)
                _, inverse_jets = p.normal_density_jets(a, degree, inverse=True)
                germ = p.central_metric_germ(a, degree)
                self.assertEqual(germ["wedge_axes"], [list(x) for x in axes])
                matrices = germ["adjoint_zeroth_order_matrices"]
                for i in range(len(axes)):
                    for j in range(len(axes)):
                        independent = G(Q(matrices[0][i][j])/2, -Q(matrices[1][i][j])/2)
                        self.assertEqual(jets[1][i][j], independent)
                        self.assertEqual(jets[0][i][j], G(int(i == j)))
                        for k in range(4):
                            product_derivative = sum((p.comb(k, r)*jets[r][i][ell]*inverse_jets[k-r][ell][j]
                                                      for r in range(k+1) for ell in range(len(axes))), G())
                            self.assertEqual(product_derivative, G(int(k == 0 and i == j)))
                self.assertTrue(any(Q(x) != 0 for matrix in matrices for row in matrix for x in row))
                self.assertFalse(germ["variable_coefficient_derivatives_discarded"])

    def test_real_wedge_conversion_retains_complex_orientation_factor(self):
        a = p.gaussian(p.fixture()["parameter"])
        actual = p.pole.coefficient_germs(a, G())
        h = p.real_current_components(a, "H_dR_Q")
        r = p.real_current_components(a, "R_Q")
        self.assertEqual(h[((0, 1), 3)], -2*p.I*(-actual["A"][-4]/6))
        self.assertEqual(r[((0,), 2)], -actual["A"][-4]/6)
        self.assertEqual(r[((1,), 2)], -p.I*r[((0,), 2)])
        self.assertTrue(all(c != G() for c in h.values()))

    def test_actual_metric_density_transport_adds_lower_terms_not_improved_threshold(self):
        a = p.gaussian(p.fixture()["parameter"])
        for current in ("R_Q", "H_dR_Q"):
            result = p.coefficient_transport_companion(a, current)
            self.assertTrue(result["highest_order_preserved"])
            self.assertFalse(result["transported_force_is_silently_original_force"])
            self.assertNotEqual(result["actual_real_components_at_nu0"],
                                result["metric_density_transported_components_at_nu0"])
            self.assertNotEqual(result["actual_real_components_at_nu0"],
                                result["metric_L2_rhs_M_inverse_transported_components_at_nu0"])
        # Multiplication by a normal factor vanishing on D changes the force.
        for j in range(1, 4):
            self.assertEqual(p.prior.cutoff_jet_transport(j, [G(), G(1)]+[G()]*(j-1)), {j-1: G(-j)})

    def test_matrix_jet_leibniz_signs_and_degree_guards(self):
        jets = [[[G(1)]], [[G(2)]], [[G(3)]], [[G(4)]]]
        self.assertEqual(p.matrix_jet_transport(3, jets, [G(5)]),
                         {3: [G(5)], 2: [G(-30)], 1: [G(45)], 0: [G(-20)]})
        for j, matrices, vector in ((True, jets, [G(1)]), (4, jets, [G(1)]), (2, jets[:2], [G(1)]), (1, jets, [G(1), G(2)])):
            with self.assertRaises(ValueError):
                p.matrix_jet_transport(j, matrices, vector)


class IntegerVariationalReceiverTests(unittest.TestCase):
    def test_all_integer_pilots_have_exact_actual_admission(self):
        for current, j in p.prior.ORDERS.items():
            for m in (3, 4, 5):
                packet = p.fixture("admission")
                packet["current"], packet["m"] = current, m
                result = p.analyze(packet)["analysis"]["result"]
                self.assertEqual(result["admission"]["Hminus_s_admitted"], m > j+1)
                self.assertTrue(result["same_actual_S_a_carrier"])
                self.assertTrue(result["flat_Gamma_and_Mellin_residue_constants_are_flat_only"])
                self.assertFalse(result["variable_heat_asymptotics_or_fractional_spectral_scale_supplied"])
                if m == j+1:
                    self.assertEqual(result["admission"]["tail_class"], "borderline-logarithm")

    def test_R_m4_and_H_m5_are_actual_new_high_order_solutions(self):
        for current, m in (("R_Q", 4), ("H_dR_Q", 5)):
            packet = p.fixture()
            packet["current"], packet["m"] = current, m
            result = p.receive_packet(packet)["analysis"]["result"]
            solution = result["native_solution"]
            self.assertEqual(solution["differential_order"], 2*m)
            self.assertTrue(solution["solution_defined_from_actual_current_not_manufactured_forcing"])
            self.assertFalse(solution["old_H0_1_Poisson_or_Global_Kummer_inverse"])
            self.assertFalse(result["actual_solution_function_evaluated"])
            self.assertTrue(result["coefficient_derivatives_and_lower_order_terms_retained"])
            self.assertIn("M_q^-1*f", result["formal_metric_L2_operator_and_forcing"])
            self.assertEqual(result["central_principal_symbol_scalar"], str(6**m))

    def test_borderline_never_emits_variational_solution(self):
        for current, m in (("R_Q", 3), ("H_dR_Q", 4), ("H_dR_Q", 3)):
            packet = p.fixture()
            packet["current"], packet["m"] = current, m
            with self.assertRaises(ValueError):
                p.analyze(packet)

    def test_explicit_full_form_energy_bounds_and_inverse(self):
        for m, degree in product((1, 3, 4, 5), (1, 2)):
            b = p.energy_bounds(m, degree)
            self.assertEqual(Q(b["energy_coercivity"]), Q(1, 4)*Q(2, 9)**(m+degree))
            self.assertEqual(Q(b["energy_boundedness"]), 4*Q(9, 2)**(m+degree))
            self.assertEqual(Q(b["coordinate_Hminus_m_inverse_bound"]), 1/Q(b["energy_coercivity"]))
        self.assertEqual(p.energy_bounds(5, 2)["energy_coercivity"], "32/4782969")

    def test_old_Hminus1_and_cross_carrier_A1_cast_still_rejected(self):
        for current in p.DEGREES:
            packet = p.fixture("old-poisson-hostile")
            packet["current"] = current
            result = p.analyze(packet)["analysis"]["result"]
            self.assertTrue(result["old_Hminus1_gate_rejects_actual_current"])
            self.assertTrue(result["unprovided_A1_to_pole_same_carrier_adapter_rejected"])
            self.assertFalse(result["inherited_irrational_Kummer_A1_metric_identified_with_S_a"])
            self.assertFalse(result["old_second_order_Poisson_boundary_or_metric_changed"])


class StrictReceiverTests(unittest.TestCase):
    def test_carrier_metric_operator_pairing_cutoff_PV_and_authority_changes_raise(self):
        changes = {"metric": "inherited-A1-Euclidean-plus-Fubini-Study", "receiver": "old-irrational-X",
                   "coordinate": "u=sigma;v=nu;inherited-A1-cast", "sheet": "independent-w2-root",
                   "current_convention": "new-PV-in-Abel-coordinate", "cutoff": "normal-chi=0-on-D",
                   "uniform_chart_guard": "one-rational-probe-implies-uniform", "operator": "(1+Delta_g)^m",
                   "domain_boundary_gauge": "H0^1-old-Dirichlet", "forcing_pairing": "silently-L_g*u=f",
                   "automatic_promotions": False, "normal_coordinate": ["1/64", "0"], "unknown": True}
        for key, value in changes.items():
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.receive_packet(packet)

    def test_literal_integer_metric_probe_and_frequency_bounds_raise(self):
        for key, value in (("m", True), ("m", "5"), ("m", Q(5)), ("m", 2), ("m", 6),
                           ("current", "order3-label-only"), ("parameter", ["-1", "0"]),
                           ("frequency", ["1", "2"]), ("frequency", ["17", "0", "0", "0"]),
                           ("frequency", [True, "0", "0", "0"]),
                           ("metric_probe", {"sigma": ["1/2", "0"], "nu": ["0", "0"]}),
                           ("metric_probe", {"sigma": ["0", "0"], "nu": ["0", "0"], "unknown": 1})):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                p.analyze(packet)
        for mode in (True, None, "fractional-spectral"):
            with self.assertRaises(ValueError):
                p.fixture(mode)
        packet = p.fixture("old-poisson-hostile")
        packet["m"] = 5
        with self.assertRaises(ValueError):
            p.analyze(packet)

    def test_metric_probe_denominators_and_failed_coefficient_bounds_raise(self):
        a = p.gaussian(p.fixture()["parameter"])
        with self.assertRaises(ValueError):
            p.metric_coefficients(a, G(1), G())
        with self.assertRaises(ValueError):
            p.metric_probe(a, {"sigma": ["0", "0"], "nu": ["0", "1/8"]})

    def test_json_roundtrip_no_alias_and_bounded_certificate(self):
        for mode in ("admission", "variational", "old-poisson-hostile"):
            packet = p.fixture(mode)
            original = deepcopy(packet)
            output = p.receive_packet(json.loads(json.dumps(packet)))
            self.assertEqual(output["analysis"]["result"]["output_sort"], "NativeVariablePolarMetric")
            output["analysis"]["input"]["parameter"][0] = "0"
            output["analysis"]["result"]["root_germ"]["R0_squared"][0] = "9"
            self.assertEqual(packet, original)
            self.assertEqual(p.fixture(mode), original)
        certificate = p.certificate()
        self.assertEqual(len(certificate["integer_admission_pilots"]), 9)
        self.assertEqual(certificate["automatic_promotions"], 0)
        json.dumps(certificate)


if __name__ == "__main__":
    unittest.main()
