"""Full-jet Gaussian/Taylor bookkeeping and actual-current hostile guards."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from math import factorial
import json
import unittest

import theory339_pole as p


class FullJetCoefficientTests(unittest.TestCase):
    def test_arbitrary_finite_gaussian_moments_and_coordinate_parity(self):
        self.assertEqual(p.normal_moment_over_sqrt_pi(0), 1)
        for n in range(40):
            self.assertEqual(p.normal_moment_over_sqrt_pi(2*n+1), 0)
            self.assertEqual(p.normal_moment_over_sqrt_pi(2*n+2),
                             Q(2*n+1, 2)*p.normal_moment_over_sqrt_pi(2*n))
        for alpha in p.normal_indices(5):
            for beta in p.normal_indices(5):
                moment = p.jet_pair_moment(alpha, beta)
                if any((x+y) % 2 for x, y in zip(alpha, beta)):
                    self.assertEqual(moment, p.Gaussian())
                self.assertEqual(moment, p.heat.conjugate(p.jet_pair_moment(beta, alpha)))

    def test_lossless_coefficient_exponents_and_mass_bookkeeping(self):
        for j, n in product(range(5), range(12)):
            for k in range(n+1):
                rows = p.coefficient_terms(j, k)
                expected = []
                for a in p.normal_indices(j):
                    for b in p.normal_indices(j):
                        moment = p.jet_pair_moment(a, b)
                        degree = (sum(a)+sum(b))//2
                        if moment != p.Gaussian() and k-j+degree >= 0:
                            expected.append((a, b, k-j+degree, moment.real/factorial(k-j+degree)))
                self.assertEqual([(tuple(row["left_normal_multiindex"]), tuple(row["right_normal_multiindex"]),
                                   row["generator_power"], Q(row["weight_over_common_1_over_4pi"])) for row in rows], expected)
                for row in rows:
                    d = (sum(row["left_normal_multiindex"])+sum(row["right_normal_multiindex"]))//2
                    self.assertEqual(-1-d+row["generator_power"], k-j-1)
        for n in range(20):
            terms = p.mass_generator_terms(n)
            self.assertEqual(sum(Q(row["coefficient"]) for row in terms), Q(int(n == 0)))
            self.assertEqual(Q(terms[0]["coefficient"]), Q((-1)**n, factorial(n)))
            self.assertEqual(Q(terms[-1]["coefficient"]), Q(1, factorial(n)))

    def test_full_pairs_are_not_principal_symbol_and_receipts_reconstruct(self):
        rows = p.coefficient_terms(2, 1)
        self.assertTrue(any(sum(r["left_normal_multiindex"]) < 2 for r in rows))
        self.assertTrue(any(r["generator_power"] == 1 for r in rows))
        for j, n in ((0, 0), (2, 4), (3, 9), (3, 64)):
            family = p.coefficient_family(j, n)
            receipt = p.expansion_receipt(j, n)
            self.assertEqual(receipt["canonical_json_sha256"], p.canonical_digest(family))
            self.assertEqual(receipt["coefficient_count"], n+1)
            self.assertEqual(receipt["retained_pairing_terms"], sum(len(row["terms"]) for row in family))
        self.assertEqual(p.jet_pair_moment((2, 0), (0, 0)), p.Gaussian(Q(-1, 2)))


class MellinAndActualCurrentTests(unittest.TestCase):
    def test_positive_poles_and_reciprocal_Gamma_cancellations(self):
        for j in range(9):
            poles = p.possible_positive_poles(j)
            self.assertEqual([row["s"] for row in poles], list(range(1, j+2)))
            self.assertEqual(sum(row["guaranteed_for_nonzero_actual_top"] for row in poles), 1)
            for m in range(15):
                value = p.nonpositive_value(j, m)
                self.assertEqual(value["heat_coefficient_index"], j+1+m)
                self.assertEqual(Q(value["reciprocal_Gamma_first_zero_coefficient"]), (-1)**m*factorial(m))
                self.assertTrue(value["pole_canceled"])
                self.assertFalse(value["continued_value_is_positive_norm_admission"])

    def test_same_actual_current_leading_and_full_transport(self):
        for boundary in ("relative", "absolute"):
            for current in p.heat.ORDERS:
                packet = p.fixture()
                packet.update(current=current, boundary=boundary)
                result = p.receive_packet(packet)["analysis"]["result"]
                a = p.metric.gaussian(packet["parameter"])
                self.assertEqual(result["leading"], p.heat.leading_companion(a, current))
                self.assertEqual(result["full_inherited_PV_transport"], p.heat.full_transport_receipt(a, current))
                self.assertTrue(result["forcing_correction_retained"])
                self.assertTrue(result["all_local_coefficients_equal_for_relative_absolute_and337Dirichlet"])
                self.assertIn("not-admission", result["positive_endpoint_integral"])
                self.assertFalse(result["expansion_convergence_or_uniform_constants_claimed"])

    def test_actual_R_subleading_top_only_hostile(self):
        for parameter in (["-1", "1/16"], ["-1", "1/32"], ["-31/32", "1/32"]):
            result = p.actual_R_subleading_companion(p.metric.gaussian(parameter))
            self.assertEqual(result["central_normal1_tangent_rows"], 4)
            self.assertTrue(result["difference_strictly_positive"])
            self.assertTrue(result["same_leading_C_and_first_residue"])
            self.assertFalse(result["second_positive_pole_itself_guaranteed_nonzero"])
            self.assertIn("U/72", result["second_positive_pole_residue_changed"])
            self.assertFalse(result["cutoff_integral_numerically_evaluated"])
        self.assertEqual(p.heat.gaussian_cross(2, 0), p.Gaussian())
        self.assertEqual(p.heat.gaussian_cross(1, 1), p.Gaussian(Q(1, 4)))
        result = p.receive_packet(p.fixture("top-only-hostile"))["analysis"]["result"]
        self.assertEqual(result["hostile"]["actual_current"], "R_Q")


class StrictReceiverTests(unittest.TestCase):
    def test_fixed_guards_and_literals(self):
        changes = {"carrier": "old-A1", "domain": "effective-L1", "operator": "trace-Laplacian",
                   "mass": True, "branch": "new-root", "current_convention": "zeta-PV",
                   "pairing": "drop-density", "full_jet": "principal-symbol-only", "cutoff": "boundary-current",
                   "forcing_transition": "metric-defect-zero", "heat_convention": "finite-modes",
                   "Mellin_convention": "trace-zeta", "tangent_integrals": "rho=1", "output": "regulator",
                   "baseline": "unfrozen", "automatic_promotions": False, "extra": "accept"}
        for key, value in changes.items():
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.receive_packet(packet)
        for key, value in (("current", True), ("current", "order3"), ("boundary", True),
                           ("boundary", "relative-in-q1-absolute-in-q2"), ("expansion_order", True),
                           ("expansion_order", "6"), ("expansion_order", -1), ("parameter", [True, "1/16"]),
                           ("parameter", ["-1", "0"]), ("parameter", ["-1", "-1/16"]),
                           ("parameter", ["-1", "1/4"])):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.receive_packet(packet)
        for mode in (None, True, "entire-zeta", "FoxH"):
            with self.assertRaises(ValueError):
                p.fixture(mode)
        for function, arguments in ((p.coefficient_terms, (True, 1)), (p.coefficient_terms, (3, False)),
                                    (p.normal_moment_over_sqrt_pi, (-1,)), (p.jet_pair_moment, ([0, 0], (0, 0))),
                                    (p.nonpositive_value, (2, True))):
            with self.assertRaises(ValueError):
                function(*arguments)

    def test_alias_JSON_and_independent_packet_copy(self):
        packet = p.fixture("all-orders")
        original = deepcopy(packet)
        response = p.execute(json.loads(json.dumps(packet)))
        response["analysis"]["input"]["parameter"][0] = "0"
        self.assertEqual(packet, original)
        self.assertIs(p.execute, p.receive_packet)
        self.assertIs(p.analyze, p.receive_packet)
        evidence = p.certificate()
        self.assertEqual(len(evidence["pilots"]), 3)
        self.assertEqual(evidence["automatic_promotions"], 0)
        json.dumps(evidence)


if __name__ == "__main__":
    unittest.main()
