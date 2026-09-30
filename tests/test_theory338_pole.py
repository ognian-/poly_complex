"""Signed all-block companions and hostile native-boundary/adapter guards."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations, product
import json
import unittest

import theory338_pole as p


class SignedComplexTests(unittest.TestCase):
    def test_all_bounded_zero_frequency_and_wedge_blocks(self):
        count = 0
        for boundary in ("relative", "absolute"):
            for frequency in product(range(3), repeat=4):
                for q in range(5):
                    for axes in combinations(range(4), q):
                        if p.eligible(boundary, frequency, axes):
                            result = p.block_companion(boundary, frequency, axes)
                            self.assertTrue(result["d_squared_zero"])
                            self.assertTrue(result["delta_squared_zero"])
                            self.assertEqual(result["Hodge_eigenvalue_over_kappa_squared"], sum(n*n for n in frequency))
                            count += 1
        self.assertEqual(count, 2*5**4)

    def test_actual_insertion_contraction_and_boundary_signs(self):
        frequency = (1, 2, 0, 1)
        r = {(0, 2): p.Gaussian(1)}
        self.assertEqual(p.scaled_differential("relative", frequency, r),
                         {(0, 1, 2): p.Gaussian(-2), (0, 2, 3): p.Gaussian(1)})
        self.assertEqual(p.scaled_differential("relative", frequency, r, adjoint=True),
                         {(2,): p.Gaussian(1)})
        a = {(1,): p.Gaussian(1)}
        self.assertEqual(p.scaled_differential("absolute", frequency, a),
                         {(0, 1): p.Gaussian(-1), (1, 3): p.Gaussian(1)})
        self.assertEqual(p.scaled_differential("absolute", frequency, a, adjoint=True),
                         {(): p.Gaussian(-2)})
        self.assertEqual(p.boundary_pattern("relative", (0, 2)),
                         ["Neumann", "Dirichlet", "Neumann", "Dirichlet"])
        self.assertEqual(p.boundary_pattern("absolute", (0, 2)),
                         ["Dirichlet", "Neumann", "Dirichlet", "Neumann"])

    def test_complex_linearity_and_adjointness(self):
        frequency = (1, 2, 3, 1)
        for boundary in ("relative", "absolute"):
            vector = {(0,): p.Gaussian(Q(1, 2), Q(2, 3)), (2,): -p.I}
            d = p.scaled_differential(boundary, frequency, vector)
            delta = p.scaled_differential(boundary, frequency, vector, adjoint=True)
            self.assertEqual(p.scaled_differential(boundary, frequency, d), {})
            self.assertEqual(p.scaled_differential(boundary, frequency, delta, adjoint=True), {})
            total = p._sum(p.scaled_differential(boundary, frequency, delta),
                           p.scaled_differential(boundary, frequency, d, adjoint=True))
            self.assertEqual(total, {axes: sum(n*n for n in frequency)*c for axes, c in vector.items()})
            for axes, coefficient in vector.items():
                for target, derivative in p.scaled_differential(boundary, frequency, {axes: p.Gaussian(1)}).items():
                    reverse = p.scaled_differential(boundary, frequency, {target: p.Gaussian(1)}, adjoint=True)
                    self.assertEqual(derivative, reverse[axes])

    def test_zero_modes_retain_mass_and_do_not_create_sine_zero(self):
        for boundary, axes in (("relative", (0, 1, 2, 3)), ("absolute", ())):
            result = p.block_companion(boundary, (0, 0, 0, 0), axes)
            self.assertEqual(result["d"], [])
            self.assertEqual(result["delta"], [])
            self.assertEqual(result["mass_shifted_eigenvalue"], {"mass": 1, "kappa_squared_factor": 0})
        for boundary, axes in (("relative", ()), ("absolute", (0,))):
            with self.assertRaises(ValueError):
                p.block_companion(boundary, (0, 0, 0, 0), axes)

    def test_frequency_wedge_and_coefficient_literals_are_guarded(self):
        for frequency in ((True, 1, 1, 1), (4, 1, 1, 1), (-1, 1, 1, 1), [1]*4, (1,)):
            with self.assertRaises(ValueError):
                p.eligible("relative", frequency, (0,))
        for axes in ([0], (1, 0), (0, 0), (True,), (4,)):
            with self.assertRaises(ValueError):
                p.eligible("relative", (1, 1, 1, 1), axes)
        for coefficient in (1, True, "1"):
            with self.assertRaises(ValueError):
                p.scaled_differential("relative", (1, 1, 1, 1), {(0,): coefficient})


class ActualMetricDefectTests(unittest.TestCase):
    def test_actual_metric_shear_nonzero_with_locally_constant_cutoff(self):
        for parameter in (["-1", "1/16"], ["-1", "1/32"], ["-31/32", "1/32"]):
            a = p.metric.gaussian(parameter)
            result = p.metric_defect_companion(a)
            beta = 2*(a*a-1)/(a*a)
            c = -p.metric.pole.coefficient_germs(a, p.Gaussian())["A"][-4]/6
            shear = {tuple(row["wedge"]): p.Gaussian(*(Q(z) for z in row["coefficient_over_pi"]))
                     for row in result["pure_sigma_squared_shear_defect"]}
            self.assertEqual(shear, {(0, 2): -beta*c, (0, 3): p.I*beta*c,
                                    (1, 2): -p.I*beta*c, (1, 3): -beta*c})
            self.assertTrue(result["nonzero_even_where_cutoff_locally_constant"])
            self.assertEqual(result["exact_normal_order"], 2)
            self.assertFalse(result["finite_central_jet_is_full_defect_or_analytic_proof"])
            self.assertIn("M_2^-1", result["full_defect"])
            self.assertTrue(result["mixed_sigma_barsigma_defect"])

    def test_full_PV_digest_and_actual_first_residue_are_preserved(self):
        for mode in ("relative", "absolute"):
            for current in p.prior.ORDERS:
                packet = p.fixture(mode)
                packet["current"] = current
                result = p.receive_packet(packet)["analysis"]["result"]
                a = p.metric.gaussian(packet["parameter"])
                self.assertEqual(result["leading"], p.prior.leading_companion(a, current))
                self.assertEqual(result["full_inherited_PV_transport"], p.prior.full_transport_receipt(a, current))
                self.assertTrue(result["d_and_delta_commute_with_heat"])
                self.assertTrue(result["first_residue_preserved"])
                self.assertFalse(result["forcing_is_exact_unmodified_deRham_pair"])
                self.assertFalse(result["adapter_defect_is_only_cutoff"])
                self.assertEqual(result["defect_negative_scale_threshold"], "s>3;strict")
                self.assertIn("D_force", result["corrected_transition"])

    def test_Dirichlet_hostile_is_domain_failure_not_new_commuting_receiver(self):
        result = p.receive_packet(p.fixture("dirichlet-hostile"))["analysis"]["result"]
        self.assertFalse(result["d_and_delta_commute_with_heat"])
        self.assertIn("first-cosine", result["hostile"]["witness"])
        self.assertIn("face-trace", result["hostile"]["failure"])
        self.assertFalse(result["hostile"]["new_receiver_constructed_in_this_mode"])


class StrictNativeReceiverTests(unittest.TestCase):
    def test_guard_mutations_extra_fields_and_literal_types_raise(self):
        changes = {"carrier": "old-A1", "domain": "L=1-from-central-sampling", "operator": "all-component-Dirichlet",
                   "mass": True, "boundary_family": "relative-q1-absolute-q2", "branch": "new-root",
                   "current_convention": "zeta-PV", "pairing": "natural-current-without-marked-star",
                   "cutoff": "boundary-supported", "forcing_transition": "F_H=dF_R;cutoff-only",
                   "heat_convention": "unsigned-finite-mesh", "tangent_integrals": "T=1", "automatic_promotions": False,
                   "baseline": "unfrozen", "output": "global-regulator", "requested_s": 4}
        for key, value in changes.items():
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.receive_packet(packet)
        for key, value in (("current", True), ("current", "order3"), ("parameter", [True, "1/16"]),
                           ("parameter", ["-1", "0"]), ("parameter", ["-1", "-1/16"]),
                           ("parameter", ["-1", "1/4"])):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.receive_packet(packet)
        for mode in (None, True, "heat", "relative-absolute"):
            with self.assertRaises(ValueError):
                p.fixture(mode)

    def test_JSON_aliases_and_certificate_preserve_input(self):
        packet = p.fixture()
        original = deepcopy(packet)
        result = p.receive_packet(json.loads(json.dumps(packet)))
        result["analysis"]["input"]["parameter"][0] = "0"
        self.assertEqual(packet, original)
        self.assertIs(p.execute, p.receive_packet)
        self.assertIs(p.analyze, p.receive_packet)
        certificate = p.certificate()
        self.assertEqual(certificate["automatic_promotions"], 0)
        self.assertEqual(len(certificate["pilots"]), 3)
        json.dumps(certificate)


if __name__ == "__main__":
    unittest.main()
