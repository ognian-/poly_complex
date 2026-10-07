"""Independent cohomology, mode counting, coefficient and scope hostiles."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import json
import unittest

import theory349_ricci as r


class ActualProductRicci(unittest.TestCase):
    def test_integral_product_cohomology_and_vertical_classes(self):
        # Product of sphere cells in dimensions0,2 and torus exterior subsets.
        degrees = [0]*5
        horizontal, vertical = [0]*5, [0]*5
        for sphere_cell, subset in product((0, 2), ((), (0,), (1,), (0, 1))):
            p = sphere_cell+len(subset)
            degrees[p] += 1
            (horizontal if sphere_cell == 0 else vertical)[p] += 1
        got = r.full_cohomology()
        self.assertEqual(degrees, got["betti"])
        self.assertEqual(horizontal, got["sphere_degree0_ranks"])
        self.assertEqual(vertical, got["sphere_degree2_ranks"])
        self.assertEqual(degrees, [1, 2, 2, 2, 1])
        self.assertEqual(got["c1_coordinates_on_u_v"], [2, 0])
        gram = got["intersection_Gram"]
        self.assertEqual(gram[0][0]*gram[1][1]-gram[0][1]*gram[1][0], -1)
        self.assertEqual(got["top_evaluation_u_a_b"], 1)

    def test_independent_heat_convolution_and_harmonic_collapse(self):
        # Polynomial (1+x^2)h +2x(h-1), times (1+x)^2 Theta.
        coefficient = [(0, 0) for _ in range(5)]
        for sq, (ha, hb) in ((0, (1, 0)), (1, (2, -2)), (2, (1, 0))):
            for Edegree, copies in ((0, 1), (1, 2), (2, 1)):
                p = sq+Edegree
                a, b = coefficient[p]
                coefficient[p] = (a+ha*copies, b+hb*copies)
        self.assertEqual(coefficient, r.heat_coefficients())
        self.assertEqual(coefficient, [(1, 0), (4, -2), (6, -4), (4, -2), (1, 0)])
        collapse = r.collapse_record()
        self.assertEqual(collapse["fixed_positive_heat_time_limit_coefficients"], [1, 2, 2, 2, 1])
        self.assertNotEqual(collapse["fixed_positive_heat_time_limit_coefficients"],
                            collapse["false_base_only_coefficients"])
        self.assertFalse(collapse["full_carrier_limit_resolvent_is_densely_defined_operator_resolvent"])
        self.assertFalse(collapse["kernel_erased"])
        self.assertEqual(collapse["pointwise_zero_heat_time_collapse_limit"], "identity")
        self.assertEqual(collapse["positive_time_limiting_semigroup_right_limit_at_zero"],
                         "sphere harmonic projection")
        self.assertFalse(collapse["zero_heat_time_and_collapse_iterated_limits_commute"])

    def test_exact_mode_and_actual_truncation_counts(self):
        mode = r.exact_mode(F(1, 4), 1, 2, 1, (-1, 2))
        self.assertEqual(mode["eigenvalue"], {"rational": "24", "pi_squared": 20})
        self.assertEqual(mode["multiplicity"], 20)
        self.assertEqual(mode["time_derivative_eigenvalue"], "96")
        for L, M, degree in product((0, 1, 2), (0, 1), range(5)):
            got = r.finite_response(F(1, 2), L, M, degree)
            # Independently count individual scalar m_l states, d/*d copies
            # and torus wedge subsets; no closed-form implementation reuse.
            dimension, zeros = 0, 0
            for q in (0, 1, 2):
                Edegree = degree-q
                if Edegree not in (0, 1, 2):
                    continue
                for ell in range(L+1):
                    if q == 1 and ell == 0:
                        continue
                    sphere_copies = (2*ell+1)*(2 if q == 1 else 1)
                    torus_copies = (1, 2, 1)[Edegree]
                    for m, n in product(range(-M, M+1), repeat=2):
                        dimension += sphere_copies*torus_copies
                        if ell == 0 and m == n == 0:
                            zeros += sphere_copies*torus_copies
            self.assertEqual(got["full_truncated_dimension"], dimension)
            self.assertEqual(got["removed_actual_zero_modes"], zeros)
            self.assertEqual(got["positive_dimension"], dimension-zeros)

    def test_period_confinement_scale_gap_and_global_fibre_hostile(self):
        packet = r.fixture("integral-period-scale")
        out = r.receive_packet(packet)["analysis"]["result"]["integral_period"]
        self.assertEqual(out["gap"], "4")
        self.assertTrue(out["supplied_global_cycle_meets_bounded_local_period_test"])
        self.assertTrue(out["integer_zero_forced_IF_bounded_and_confined"])
        packet["cycle_coefficients"] = [1, 0]
        out = r.receive_packet(packet)["analysis"]["result"]["integral_period"]
        self.assertEqual(out["c1_pairing"], 2)
        self.assertEqual(out["rescaled_period"]["pi"], "16")
        self.assertFalse(out["supplied_global_cycle_meets_bounded_local_period_test"])
        self.assertTrue(out["nonzero_global_fibre_obstruction"])
        packet["cycle_coefficients"] = [0, 1]
        out = r.receive_packet(packet)["analysis"]["result"]["integral_period"]
        self.assertFalse(out["base_disc_Stokes_compatible"])
        self.assertIsNone(out["normalized_period_in_units_2pi_if_base_zero"])
        hostile = r.receive_packet(r.fixture("remaining-time-hostile"))["analysis"]["result"]["integral_period"]
        self.assertEqual(hostile["rescaled_period"], {"rational": "0", "pi": "4"})
        self.assertFalse(hostile["scale_gap_diverges_as_tau_to_zero"])
        self.assertEqual(hostile["limit"], "P1 x C, nonexact")
        self.assertFalse(hostile["integer_zero_forced_IF_bounded_and_confined"])

    def test_finite_response_signs_depend_on_actual_parameter(self):
        for ell, N in product((0, 1, 2, 3), (0, 1, 4)):
            if ell == N == 0:
                continue
            mode = r.exact_mode(F(1, 4), 0, ell, 0, (N, 0))
            receipt = r.positive_response(mode, F(1, 4))
            a = ell*(ell+1)
            # Substitute positive indeterminate pi^2 with rational z solely
            # to verify a universal polynomial identity, never to evaluate pi.
            for z in (F(1), F(2), F(7, 3)):
                b, tau = 4*N*N*z, F(1, 4)
                second = 1/tau**2-b*b/(a+b*tau)**2
                numerator = a*(a+2*b*tau)
                self.assertEqual(second, numerator/(tau**2*(a+b*tau)**2))
                encoded = receipt["d2_tau_numerator"]
                self.assertEqual(F(encoded["rational"])+F(encoded["pi_squared"])*z, numerator)
                self.assertGreaterEqual(second, 0)
            self.assertEqual(receipt["strict_both"], ell > 0)
            self.assertTrue(receipt["rho_log_concave"])
            self.assertTrue(receipt["tau_log_convex"])
            self.assertFalse(receipt["log_or_pi_numerically_evaluated"])
        empty = r.finite_response(F(1, 4), 0, 0, 2)
        self.assertEqual(empty["positive_dimension"], 0)
        self.assertFalse(empty["strict_if_positive_sphere_mode_present"])

    def test_positive_domain_comparison_has_no_uniform_tau0_bound(self):
        # On fixed labels lambda_tau=a/tau+b; common domain comparison is
        # exact for each tau, but the vertical positive sector ratio diverges.
        for tau in (F(1), F(1, 2), F(1, 4), F(1, 16)):
            for a, b in product((0, 2, 6), (0, 4, 8)):
                reference, current = F(a)+b, F(a)/tau+b
                self.assertGreaterEqual(current, reference)
                self.assertLessEqual(current, reference/tau)
            self.assertEqual((F(2)/tau)/2, 1/tau)
        self.assertFalse(r.operator_record()["uniform_domain_norm_equivalence_at_tau0"])

    def test_strict_guard_and_parameter_hostiles(self):
        changes = [
            ("c1_fibre", 1), ("c1_fibre", True),
            ("scale_recipe", "tau"), ("trace", "normalized finite probability"),
            ("collapse_carrier", "torus base only"), ("unitary", "identity"),
            ("domain", "all L2"), ("orientation", "unsigned"),
            ("automatic_promotions", True), ("automatic_promotions", 1),
            ("time", "1"), ("time", "-1/2"), ("time", 0.75), ("time", "2/4"),
            ("heat_time", "0"), ("period_bound", "0"),
            ("torus_mode", [True, 0]), ("torus_mode", [1.0, 0]),
            ("cycle_coefficients", [F(1, 2), 0]), ("cycle_coefficients", [0.5, 0]),
            ("ell", True), ("ell", 33), ("cutoff_torus", 4),
        ]
        for key, value in changes:
            packet = r.fixture(); packet[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                r.receive_packet(packet)
        packet = r.fixture(); packet.update(sphere_degree=1, ell=0)
        with self.assertRaises(ValueError): r.receive_packet(packet)
        packet = r.fixture("finite-mode-response"); packet.update(ell=0, torus_mode=[0, 0])
        with self.assertRaisesRegex(ValueError, "zero mode"): r.receive_packet(packet)
        packet = r.fixture(); packet["unearned_RDIC"] = True
        with self.assertRaises(ValueError): r.receive_packet(packet)

    def test_supplied_modes_are_serializable_and_one_authority_family(self):
        for mode in r.MODES:
            packet = r.fixture(mode); before = deepcopy(packet)
            receipt = r.receive_packet(packet)
            self.assertEqual(packet, before)
            self.assertTrue(receipt["accepted"])
            result = receipt["analysis"]["result"]
            self.assertEqual(result["output_sort"], r.OUTPUT_SORT)
            self.assertFalse(result["standing_hard_gate_discharged"])
            self.assertFalse(result["formal_verification"])
            json.dumps(receipt)
        ev = r.evidence()
        self.assertEqual(ev["companion_mathematical_families"], 1)
        self.assertFalse(ev["numerical_heat_sum_or_quadrature_performed"])
        json.dumps(ev)


if __name__ == "__main__":
    unittest.main()
