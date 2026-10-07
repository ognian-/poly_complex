"""Boundary controls and independent rational reconstruction for one pilot."""
from copy import deepcopy
from fractions import Fraction as F
import json
import unittest

import theory348_diffuse as n


class DiffuseReceiver(unittest.TestCase):
    def test_independent_fibre_and_normalized_trace(self):
        packet = n.fixture("operator-domain")
        packet.update(a="2/3", x="3/2")
        result = n.receive_packet(packet)["analysis"]["result"]
        fibre = result["exact_supplied_fibre"]
        # Construct this sample directly, independently of n.matrix/exact_fibre.
        a11, a12, a22 = F(31, 12), F(1, 3), F(29, 6)
        self.assertEqual(fibre["matrix"], [[str(a11), str(a12)], [str(a12), str(a22)]])
        self.assertEqual(F(fibre["determinant"]), a11*a22-a12*a12)
        self.assertEqual(F(fibre["normalized_fibre_trace"]), (a11+a22)/2)
        self.assertEqual(F(result["analytic_receipt"]["normalized_trace"]["tau_A"]), F(10, 3))
        self.assertEqual(fibre["A0_V_commutator"], [["0", "-9/8"], ["9/8", "0"]])
        self.assertEqual(fibre["A0_Aa_commutator"], [["0", "-3/4"], ["3/4", "0"]])
        det = a11*a22-a12*a12
        self.assertEqual(F(fibre["normalized_logdet_derivative_density"]),
                         (a11+a22-2*a12)/(4*det))

    def test_zero_endpoint_is_admitted_without_a_gap_or_original_strip_derivative(self):
        packet = n.fixture("heat-mellin"); packet["a"] = "0"
        result = n.receive_packet(packet)["analysis"]["result"]["analytic_receipt"]
        self.assertTrue(result["heat_mellin"]["baseline_formula_applies_to_supplied_a"])
        self.assertFalse(result["operator"]["uniform_positive_gap"])
        self.assertEqual(result["operator"]["kernel_trace"], "0")
        self.assertFalse(result["response"]["original_strip_differentiation_at_a0_valid"])
        self.assertEqual(result["response"]["original_real_probe_right_Mellin_derivative"], "-infinity")
        self.assertEqual(result["determinant"]["supplied_a_response"], "infinite right derivative")
        self.assertFalse(result["determinant"]["endpoint_Lipschitz"])

    def test_positive_a_retains_sharp_strip_and_distinct_heat_coefficient(self):
        result = n.receive_packet(n.fixture("heat-mellin"))["analysis"]["result"]["analytic_receipt"]
        self.assertEqual(result["heat_mellin"]["exact_absolute_heat_strip"],
                         {"left":"0", "right":"1/2", "endpoints_included":False})
        self.assertFalse(result["heat_mellin"]["baseline_formula_applies_to_supplied_a"])
        self.assertFalse(result["heat_mellin"]["positive_a_Gamma_or_FoxH_closed_form_supplied"])
        self.assertFalse(result["operator"]["compact_resolvent"])
        self.assertFalse(result["operator"]["bottom_finite_cluster"])
        self.assertFalse(result["operator"]["operator_exponential_monotonicity_claimed"])
        self.assertFalse(result["heat_mellin"]["a0_and_t_infinity_limits_commute"])

    def test_exact_log_tail_cutoff_is_not_numerical_integration(self):
        packet = n.fixture("determinant-response"); packet["delta"] = "1/32"; packet["R"] = 12
        result = n.receive_packet(packet)["analysis"]["result"]["analytic_receipt"]
        self.assertEqual(result["determinant"]["clipped_log_tail"]["epsilon"], "1/1024")
        self.assertEqual(result["determinant"]["clipped_log_tail"]["exact_upper_bound"], "1/16")
        self.assertEqual(result["determinant"]["upper_log_tail"]["unevaluated_bound"],
                         "exp(-12)*(log(6)+26)")
        self.assertFalse(result["analytic_integrals_evaluated"])
        self.assertFalse(result["numerical_quadrature_performed"])
        self.assertFalse(result["transcendental_constants_evaluated"])
        self.assertFalse(result["determinant"]["weak_convergence_alone_used"])
        self.assertFalse(result["determinant"]["derivative_uniform_integrability"])

    def test_hostile_receiver_trace_domain_branch_and_authority_casts(self):
        changes = [
            ("trace", "scalar-average"), ("domain", "compact-resolvent-domain"),
            ("receiver", "M2(C)"), ("coefficient", "Q"),
            ("branch", "principal-complex-contour-without-guards"),
            ("grading", "topological-dimension-two"),
            ("automatic_promotions", True), ("automatic_promotions", 1),
        ]
        for key, value in changes:
            packet = n.fixture(); packet[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                n.receive_packet(packet)
        packet = n.fixture(); packet["source_metadata"] = {"proved":True}
        with self.assertRaises(ValueError): n.receive_packet(packet)

    def test_hostile_parameters_and_strip_endpoints(self):
        changes = [
            ("a", "-1"), ("a", "5"), ("a", 0), ("a", 0.5), ("a", "2/2"),
            ("x", "0"), ("t", "0"), ("t", "9"),
            ("s", "0"), ("s", "1/2"), ("s", "-3/4"), ("s", "1/4+1j"),
            ("delta", "0"), ("delta", "2"), ("R", True), ("R", 1.0), ("R", 33),
            ("a", "1/1000001"), ("a", "1"*65),
        ]
        for key, value in changes:
            packet = n.fixture(); packet[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                n.receive_packet(packet)
        packet = n.fixture("second-response"); packet["a"] = "1"
        with self.assertRaisesRegex(ValueError, "requires a=0"): n.receive_packet(packet)
        for a, x in [(0.5, F(1)), (F(-1), F(1)), (F(1), F(0))]:
            with self.assertRaises(ValueError): n.exact_fibre(a, x)

    def test_modes_and_certificate_are_one_family_serializable_receipts(self):
        for mode in n.MODES:
            packet = n.fixture(mode); original = deepcopy(packet)
            out = n.receive_packet(packet)
            self.assertEqual(packet, original)
            self.assertTrue(out["accepted"])
            self.assertEqual(out["analysis"]["result"]["output_sort"], n.OUTPUT_SORT)
            self.assertIs(type(out["automatic_promotions"]), int)
            self.assertEqual(out["automatic_promotions"], 0)
            self.assertFalse(out["analysis"]["result"]["standing_hard_gate_discharged"])
        certificate = n.certificate()
        self.assertEqual(certificate["exact_fibre_probe_count"], 12)
        self.assertEqual(certificate["companion_family_count"], 1)
        self.assertFalse(certificate["numerical_quadrature_performed"])
        self.assertFalse(certificate["formal_verification"])
        json.dumps(certificate)
        with self.assertRaises(ValueError): n.fixture("general-FoxH")
        with self.assertRaises(ValueError): n.receive_packet([])


if __name__ == "__main__":
    unittest.main()
