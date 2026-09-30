"""Exact heat normalizations and hostile same-receiver authority guards."""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from math import factorial
import json
import unittest

import theory337_pole as p


class GaussianNormalizationTests(unittest.TestCase):
    def test_real_moments_reconstruct_holomorphic_normalization(self):
        self.assertEqual([p.normal_gaussian_moment(k) for k in range(7)],
                         [Q(1), Q(0), Q(1, 2), Q(0), Q(3, 4), Q(0), Q(15, 8)])
        for j in range(4):
            self.assertEqual(p.gaussian_cross(j, j), p.Gaussian(Q(factorial(j), 4**j)))
            for k in range(4):
                if j != k:
                    self.assertEqual(p.gaussian_cross(j, k), p.Gaussian())

    def test_normal_symbol_keeps_complex_derivative_half_factor(self):
        symbol = p.holomorphic_symbol(2)
        self.assertEqual(symbol[(2, 0)], p.Gaussian(Q(-1, 4)))
        self.assertEqual(symbol[(1, 1)], p.I/2)
        self.assertEqual(symbol[(0, 2)], p.Gaussian(Q(1, 4)))
        for value in (True, -1, 4, "2"):
            with self.assertRaises(ValueError):
                p.holomorphic_symbol(value)
        for value in (True, -1, 7, "2"):
            with self.assertRaises(ValueError):
                p.normal_gaussian_moment(value)


class ActualCurrentLeadingTests(unittest.TestCase):
    def test_R_H_factors_and_Mellin_residue_are_exact(self):
        for parameter in (["-1", "1/16"], ["-1", "1/32"]):
            a = p.prior.prior.gaussian(parameter)
            a4 = -3*p.I*a/(2*(a-1)*(a+1)**2)
            norm = p.prior.prior.norm(a4)
            r = p.leading_companion(a, "R_Q")
            h = p.leading_companion(a, "H_dR_Q")
            self.assertEqual(Q(r["leading_C"]["rational_factor"]), norm/576)
            self.assertEqual(Q(h["leading_C"]["rational_factor"]), norm/384)
            self.assertEqual(Q(r["first_Mellin_residue"]["rational_factor"]), norm/1152)
            self.assertEqual(Q(h["first_Mellin_residue"]["rational_factor"]), norm/2304)
            self.assertEqual(r["leading_C"]["pi_power"], 1)
            self.assertEqual(h["top_Abel_real_wedges"],
                             [{"wedge": [0, 1], "constant_over_c": ["0", "-2"]}])
            self.assertIn("positive-symbolic", r["unevaluated_tangential_integral"])
            self.assertFalse(r["actual_cutoff_integral_or_heat_constant_numerically_evaluated"])

    def test_ordinary_divisor_retains_nontrivial_tangential_weight(self):
        a = p.prior.prior.gaussian(p.fixture()["parameter"])
        ordinary = p.leading_companion(a, "ordinary-divisor")
        self.assertEqual(ordinary["normal_order"], 0)
        self.assertEqual(ordinary["leading_C"],
                         {"rational_factor": "1/4", "pi_power": -1, "integral_symbol": "W"})
        self.assertIn("/|r(nu)|^2", ordinary["unevaluated_tangential_integral"])
        self.assertNotEqual(ordinary["unevaluated_tangential_integral"], "T")

    def test_full_lower_transport_is_compact_but_reconstructible(self):
        a = p.prior.prior.gaussian(p.fixture()["parameter"])
        for current in p.ORDERS:
            full = p.prior.actual_test_jet_transport(a, current)
            digest = sha256(json.dumps(full, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
            compact = p.full_transport_receipt(a, current)
            self.assertEqual(compact["canonical_json_sha256"], digest)
            self.assertEqual(compact["test_functional_rows"], len(full["test_functional_rows"]))
            self.assertTrue(compact["all_lower_form_and_composition_rows_retained_in_reconstruction"])
            if current != "ordinary-divisor":
                self.assertGreater(compact["test_functional_rows"], compact["highest_normal_test_rows"])
            self.assertNotIn("real_Jacobian_sigma_series", compact)


class HeatResidueAuthorityTests(unittest.TestCase):
    def test_every_current_keeps_one_power_remainder_and_first_pole(self):
        for current, j in p.ORDERS.items():
            packet = p.fixture()
            packet["current"] = current
            result = p.receive_packet(packet)["analysis"]["result"]
            self.assertEqual(result["first_pole"], str(j+1))
            self.assertEqual(result["Mellin_meromorphic_half_plane"], f"Re(s)>{j}")
            self.assertEqual(result["heat_remainder"], f"E(t)=C*t^(-{j+1})+O(t^(-{j}));t-downarrow0")
            self.assertTrue(result["C_strictly_positive"])
            self.assertTrue(result["actual_force_not_replaced_by_top_jet"])
            self.assertIn("not-finite-modes", result["remainder_authority"])
            self.assertFalse(result["numerical_heat_constant_current_norm_solution_or_radius_evaluated"])
            self.assertFalse(result["old_Hminus1_global_cycle_regulator_or_standing_hard_gate_changed"])

    def test_endpoint_positive_integral_diverges_despite_continuation(self):
        for current in p.ORDERS:
            packet = p.fixture("endpoint-hostile")
            packet["current"] = current
            result = p.execute(packet)["analysis"]["result"]
            self.assertEqual(result["endpoint"]["positive_Mellin_integral"], "+infinity")
            self.assertIn("Gamma(J+1)^-1", result["endpoint"]["Gamma_normalized_truncated_integral"])
            self.assertIn("=C*log(1/epsilon)", result["endpoint"]["unnormalized_truncated_integral"])
            self.assertFalse(result["endpoint"]["continuation_value_or_finite_part_is_admission"])
            self.assertFalse(result["Gamma_continuation_is_finite_current_norm"])


class StrictHeatInterfaceTests(unittest.TestCase):
    def test_domain_branch_contour_pairing_cutoff_and_authority_mutations_raise(self):
        changes = {"carrier": "old-A1", "operator": "formal-Delta", "domain": "effective-L=1/64",
                   "branch": "independent-R0-root", "current_convention": "new-zeta-PV",
                   "pairing": "star_g-instead-of-marked-star", "cutoff": "trace1-only-not-near-D",
                   "tangential_input": "T=1-from-unexamined-cutoff", "heat_convention": "finite-sine-mesh",
                   "automatic_promotions": False, "baseline": "unknown", "output": "global-regulator",
                   "requested_s": "4"}
        for key, value in changes.items():
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.receive_packet(packet)

    def test_literal_modes_currents_parameters_are_guarded(self):
        for mode in (None, True, "heat", "spectral-inverse"):
            with self.assertRaises(ValueError):
                p.fixture(mode)
        for key, value in (("parameter", ["-1", "0"]), ("parameter", ["-1", "1/4"]),
                           ("parameter", ["-1", "-1/16"]), ("parameter", [True, "1/16"]),
                           ("current", True), ("current", "order3-label")):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                p.receive_packet(packet)

    def test_JSON_aliases_and_certificate_do_not_alias_input(self):
        for mode in p.MODES:
            packet = p.fixture(mode)
            original = deepcopy(packet)
            output = p.receive_packet(json.loads(json.dumps(packet)))
            output["analysis"]["input"]["parameter"][0] = "0"
            output["analysis"]["result"]["leading"]["top_Abel_real_wedges"][0]["wedge"][0] = 3
            self.assertEqual(packet, original)
        self.assertIs(p.analyze, p.receive_packet)
        self.assertIs(p.execute, p.receive_packet)
        receipt = p.certificate()
        self.assertEqual(len(receipt["pilots"]), 3)
        self.assertEqual(receipt["automatic_promotions"], 0)
        json.dumps(receipt)


if __name__ == "__main__":
    unittest.main()
