"""Focused new identities and hostiles, without broad historical replay."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations, product
import unittest
import theory329_hodge as h


class NativeAnchorTests(unittest.TestCase):
    def test_full_native_T_and_S_small_words(self):
        receipt = h.anchor_checks(3)
        self.assertEqual(receipt["native_words_checked"], 585)
        self.assertGreater(receipt["nonzero_T_words"], 0)
        self.assertGreater(receipt["nonzero_S_words"], 0)

    def test_changed_gauges_crossed_words_and_large_exponents(self):
        for q in (Q(0), Q(1), Q(-2, 5), Q(3, 7)):
            self.assertTrue(h.anchor_checks(2, q)["T_boundary_equals_actual_anchor_defect"])
        self.assertEqual(h.anchor_checks(4)["native_words_checked"], 649)
        for word in ((("g", 10001), ("g", -10003), ("c0", 0)),
                     (("fi", -10003), ("a0", 10001), ("g", 0), ("ci", 0))):
            self.assertEqual(h.anchor_boundary(word), h.anchor_defect(word))
            self.assertEqual(h.ternary_boundary(word), h.ternary_faces(word))

    def test_independent_tensor_T_reconstruction(self):
        def actual_T(word, q):
            result = {}
            for i in range(1, len(word)):
                degree = sum(h.native.DEG[k]-1 for k, exponent in word[:i])
                sign = (-1)**(degree+1)
                for left, a in h.native.bar_homotopy(word[:i], q).items():
                    for right, b in h.parent.native_log_transfer(word[i:], q).items():
                        result[(left, right)] = result.get((left, right), Q(0))+sign*a*b
            return {k:v for k,v in result.items() if v}
        for q in (Q(1, 2), Q(-2, 5)):
            for word in ((("g", 0), ("c0", 0)),
                         (("g", 0), ("g", 0), ("ci", 0)),
                         (("f0", 3), ("g", -4), ("c0", 0))):
                self.assertEqual(actual_T(word, q), h.anchor_homotopy(word, q))

    def test_nonzero_witnesses_and_removed_correction_hostiles(self):
        word = (("g", 0), ("c0", 0))
        self.assertTrue(h.anchor_homotopy(word))
        hostile = (("f0", 1), ("c0", 0))
        self.assertTrue(h.anchor_defect(hostile))
        self.assertFalse(h.anchor_homotopy(hostile))
        self.assertEqual(h.anchor_boundary(hostile), h.anchor_defect(hostile))
        ternary = (("g", 0), ("g", 0), ("c0", 0))
        self.assertTrue(h.anchor_ternary(ternary))
        self.assertTrue(h.ternary_faces(ternary))
        self.assertEqual(h.ternary_boundary(ternary), h.ternary_faces(ternary))


class ActualSingularIntegrationTests(unittest.TestCase):
    def test_all_interval_and_triangle_degree_combinations(self):
        result = h.integration_checks(2)
        self.assertEqual(result["receipts"][0]["bilinear_pairs_checked"], 36)
        self.assertEqual(result["receipts"][1]["bilinear_pairs_checked"], 576)
        self.assertEqual(len(result["receipts"][0]["all_degree_combinations"]), 4)
        self.assertEqual(len(result["receipts"][1]["all_degree_combinations"]), 9)

    def test_higher_polynomials_and_nonclosed_triangle_forms(self):
        result = h.integration_checks(3)
        self.assertEqual(result["receipts"][0]["bilinear_pairs_checked"], 64)
        self.assertEqual(result["receipts"][1]["bilinear_pairs_checked"], 1600)
        alpha = h.monomial_form(2, (2, 1), (1,))
        beta = h.monomial_form(2, (1, 2), (0,))
        self.assertTrue(h.de_rham(alpha).terms)
        self.assertTrue(h.de_rham(beta).terms)
        self.assertEqual(h.integration_boundary(alpha, beta), h.integration_defect(alpha, beta))

    def test_literal_interval_ordered_double_integral(self):
        for a, b in product(range(5), repeat=2):
            alpha = h.monomial_form(1, (a,), (0,))
            beta = h.monomial_form(1, (b,), (0,))
            self.assertEqual(h.integration_homotopy(alpha, beta),
                             {(0, 1): Q(1, (a+1)*(a+b+2))})
        f = h.monomial_form(1, (1,))
        dt = h.monomial_form(1, (0,), (0,))
        self.assertEqual(h.integration_defect(f, dt), {(0, 1): Q(1, 2)})
        self.assertEqual(h.integration_defect(dt, f), {(0, 1): Q(-1, 2)})

    def test_triangle_iterated_integrals_and_pointed_scope(self):
        xdy = h.monomial_form(2, (1, 0), (1,))
        dx = h.monomial_form(2, (0, 0), (0,))
        area = h.monomial_form(2, (0, 0), (0, 1))
        self.assertEqual(h.integration_homotopy(xdy, dx), {(1, 2): Q(-1, 12)})
        self.assertEqual(h.integration_homotopy(dx, area), {(0, 1, 2): Q(1, 6)})
        self.assertEqual(h.integration_homotopy(area, dx), {(0, 1, 2): Q(-1, 12)})
        # Restricting xdy to edge12 and contracting there to vertex1 gives
        # primitive t-t^2/2, not ambient h(xdy)=t(1-t)/2.
        local_first_vertex_value = -Q(1, 2)+Q(1, 6)
        self.assertNotEqual(local_first_vertex_value, Q(-1, 12))

    def test_actual_affine_stokes_and_radial_identity(self):
        for n in (1, 2):
            for alpha in h.polynomial_forms(n, 2):
                self.assertEqual(h.integration(h.de_rham(alpha)),
                    h.cochain_delta(h.integration(alpha), alpha.degree, n))
                self.assertEqual(h.form_add(h.de_rham(h.radial_h(alpha)),
                                           h.radial_h(h.de_rham(alpha))),
                    h.form_add(alpha, h.form_scale(h.vertex_projection(alpha), -1)))


class PeriodAndGuardTests(unittest.TestCase):
    def test_legendre_reduction_and_symmetric_square(self):
        result = h.pf_checks()
        self.assertEqual(result["algebraic_reduction_points_checked"], 16)
        self.assertFalse(result["ordinary_boundary_integral_exists"])
        self.assertFalse(result["normalized_Asakura_jet_or_numeric_bound_produced"])
        self.assertEqual(result["leading_coefficient_over_i_probe"],
                         ["196992/1025", "-6144/1025"])

    def test_exact_native_cut_Laurent_expansion(self):
        for a in (Q(-7, 8), Q(2), Q(2, 3)):
            coefficients = h.cut_laurent_coefficients(a)
            self.assertNotEqual(coefficients[-4], 0)
            self.assertEqual(coefficients[-4], -3*a/(2*(a-1)*(a+1)**2))
            for s in (Q(1, 7), Q(-1, 5)):
                self.assertEqual(h.cut_primitive_over_i(a, s),
                                 sum(c*s**p for p, c in coefficients.items()))
        for a, s in ((Q(-1), Q(1, 2)), (Q(2), Q(0))):
            with self.assertRaises(ValueError):
                h.cut_primitive_over_i(a, s)

    def test_receiver_authority_period_and_scope_hostiles(self):
        for mode, field, value in (
            ("relative", "comparison", "strict-identity-prefix"),
            ("relative", "gauge", "2/4"),
            ("relative", "gauge", 0.5),
            ("relative", "max_arity", True),
            ("relative", "periods", ["1", "1"]),
            ("integration", "basepoint", "initial-vertex-per-face"),
            ("integration", "ordering", "reversed-AW"),
            ("integration", "comparison", "global-A-infinity"),
            ("integration", "polynomial_degree", True),
            ("regulator", "normalization", "evaluated-Asakura-regular-data"),
            ("regulator", "output", "ordinary-integrated-forcing"),
        ):
            packet = h.fixture(mode)
            packet[field] = value
            self.assertFalse(h.receive_packet(packet)["accepted"], (mode, field))
        for mode in ("relative", "integration", "regulator"):
            packet = h.fixture(mode)
            packet["promotion"] = True
            self.assertFalse(h.receive_packet(packet)["accepted"])

    def test_public_wrapper_nonaliasing_and_zero_promotions(self):
        for mode in ("relative", "integration", "regulator"):
            packet = h.fixture(mode)
            original = deepcopy(packet)
            received = h.receive_packet(packet)
            self.assertTrue(received["accepted"])
            self.assertEqual(received["analysis"]["automatic_promotions"], 0)
            self.assertFalse(received["analysis"]["standing_hard_gate_discharged"])
            received["analysis"]["input"]["receiver"] = "changed"
            self.assertEqual(packet, original)
        self.assertFalse(h.receive_packet(None)["accepted"])
        with self.assertRaises(ValueError):
            h.analysis({})


if __name__ == "__main__":
    unittest.main()
