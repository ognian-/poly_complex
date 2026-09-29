"""Independent rational reconstruction and hostile tests for the cluster port."""
from copy import deepcopy
from fractions import Fraction as F
import unittest

import theory325_rdic as r


def inner(v, w):
    return sum((x*y/F(i+j+1) for i, x in enumerate(v) for j, y in enumerate(w)), F(0))


def actual_image(w, kind, a):
    result = [F(0)]*(len(w)+2)
    for j, x in enumerate(w):
        if j >= 2:
            result[j-2] += (-j*(j-1)+(2 if kind == "singular" else 0))*x
        result[j+2] += a*x
    return result


class ActualClusterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = r.analysis(r.fixture())
        spec = r.fixture()
        spec["request"]["shift"] = "-3"
        cls.shifted = r.analysis(spec)

    def test_native_domains_and_independent_block_residual(self):
        alo, ahi = map(F, self.base["uniform_unit_potential_window"])
        residual_squared, upper_means, slopes = F(0), [], []
        for square in self.base["inherited_scalar_certificates"]:
            witness = square["trial_witnesses"][square["response"]["witness_index"]]
            w = list(map(F, witness["polynomial"]))
            self.assertEqual(w[0], 0)
            if square["kind"] == "singular":
                self.assertEqual(w[1], 0)
                self.assertEqual(sum((i+1)*x for i, x in enumerate(w)), 0)
                # w'+w/t has both zero boundary values, not just a formal Robin label.
                factor = [(i+1)*x for i, x in enumerate(w)][1:]
                self.assertEqual(factor[0], 0)
                self.assertEqual(sum(factor), 0)
            else:
                self.assertEqual(sum(w), 0)
            norm = inner(w, w)
            residuals = []
            for a in (alo, ahi):
                aw = actual_image(w, square["kind"], a)
                mean = inner(w, aw)/norm
                residuals.append(inner(aw, aw)/norm-mean**2)
            residual_squared += max(residuals)
            upper_means.append(inner(w, actual_image(w, square["kind"], ahi))/norm)
            slopes.append(inner(w, [F(0), F(0)]+w)/norm)
        block = self.base["cluster"]["block_residual"]
        self.assertEqual(F(block["residual_Hilbert_Schmidt_squared_upper"]), residual_squared)
        self.assertEqual(F(block["trial_compression_uniform_upper"]), max(upper_means)+4)
        self.assertEqual(F(block["trial_trace_position"]), sum(slopes))
        gap = F(block["outer_gap_lower"])
        self.assertEqual(gap, 32-max(upper_means)-4)
        self.assertGreater(gap, 5)
        self.assertEqual(F(block["outside_cluster_trial_mass_upper"]), residual_squared/gap**2)
        self.assertGreaterEqual(F(block["trace_response_error_upper"])**2, 8*residual_squared/gap**2)

    def test_actual_crossing_is_enclosed_and_outer_isolation_survives(self):
        crossing = self.base["internal_crossing"]
        low, high = map(F, crossing["certified_location_interval"])
        self.assertTrue(crossing["entire_enclosure_inside_shift_window"])
        self.assertTrue(-4 < low < high < -3)
        singular, regular = self.base["inherited_scalar_certificates"]
        sl, sh = map(F, singular["unit_ground_interval"])
        ol, oh = map(F, regular["unit_ground_interval"])
        self.assertEqual(low, (ol-sh)/2)
        self.assertEqual(high, (oh-sl)/2)
        # At both window ends all exact compatible eigenvalues have opposite order.
        self.assertLess(sh-oh-8, 0)
        self.assertLess(sh-ol-8, 0)
        self.assertGreater(sl-oh+8, 0)
        self.assertFalse(self.base["inner_cluster_gap_required"])
        self.assertFalse(crossing["global_analytic_ordered_individual_eigenvectors_claimed"])

    def test_shift_invariance_of_sum_response_and_projector_certificate(self):
        self.assertEqual(self.base["cluster"], self.shifted["cluster"])
        self.assertEqual(self.base["internal_crossing"], self.shifted["internal_crossing"])
        self.assertNotEqual(self.base["block_square_heat_trace_interval"],
                            self.shifted["block_square_heat_trace_interval"])
        c = self.base["cluster"]
        gap = F(c["block_residual"]["outer_gap_lower"])
        self.assertEqual(list(map(F, c["uniform_second_response_interval"])), [-1/gap, 0])
        self.assertEqual(F(c["unit_Taylor_remainder_coefficient"]), 1/(2*gap))
        self.assertEqual(F(c["projector_d_unit_potential_Hilbert_Schmidt_norm_upper"]), 1/gap)
        lo, hi = map(F, c["d_unit_sum_d_unit_potential_interval"])
        self.assertTrue(0 < lo < hi < 2)

    def test_crossing_model_curvature_uses_only_outer_gap(self):
        # A0=diag(1,1,5), P=diag(1,1,0),
        # X=(e1+e3)(e1+e3)^*/2 is a positive contraction.
        # Its cluster is internally double at zero; QXP has squared HS norm 1/4.
        rnk, gap, coupling_squared = 2, F(4), F(1, 4)
        second = -2*coupling_squared/gap
        self.assertEqual(second, F(-1, 8))
        self.assertGreaterEqual(second, -F(rnk)/(2*gap))
        projector_derivative_squared = 2*coupling_squared/gap**2
        self.assertLessEqual(projector_derivative_squared, F(rnk)/(2*gap**2))
        # A trial vector (12 e1+5 e3)/13 plus e2 has rational residual data.
        mean = F(144+125, 169)
        variance = F(144+625, 169)-mean**2
        actual_leakage = F(25, 169)
        self.assertLessEqual(actual_leakage, variance/(5-mean)**2)

    def test_shifted_heat_and_tail_are_native_and_keep_trace_conventions(self):
        for packet in (self.base, self.shifted):
            m = packet["coefficient_fibre_complex_dimension"]
            self.assertEqual(m, 2)
            self.assertNotEqual(F(packet["coefficient_projection_normalized_trace"]), m)
            scalars = packet["heat_scalar_packets"]
            self.assertEqual(list(map(F, packet["block_square_heat_trace_interval"])),
                             [m*sum(F(x["trace_interval"][i]) for x in scalars) for i in (0, 1)])
            self.assertEqual(F(packet["block_heat_omitted_tail_upper"]),
                             m*sum(F(x["omitted_tail_upper"]) for x in scalars))
            for scalar in scalars:
                ratio = F(scalar["tail_geometric_ratio_upper"])
                self.assertTrue(0 <= ratio < 1)
                self.assertGreater(F(scalar["omitted_tail_upper"]), 0)
                for row in scalar["prefix"]:
                    lo, hi = map(F, row["physical_square_interval"])
                    self.assertTrue(0 < lo < hi)
            self.assertFalse(packet["coefficient_trace_used_as_spatial_multiplicity"])
            self.assertFalse(packet["shifted_receiver_claimed_to_be_original_Dirac_square"])
        self.assertIsNone(self.shifted["original_selected_Dirac_heat_at_shift_zero"])
        self.assertEqual(list(map(F, self.base["original_selected_Dirac_heat_at_shift_zero"])),
                         [2+2*F(x) for x in self.base["block_square_heat_trace_interval"]])

    def test_dilation_units_and_rank(self):
        # Preserve a=s*c^2*ell^4 by ell=2,c=1/4; unit cluster is unchanged.
        spec = r.fixture()
        spec["request"].update({"length": "2", "amplitude": "1/4", "heat_time": "4/3"})
        packet = r.analysis(spec)
        self.assertEqual(packet["unit_potential_interval"], self.base["unit_potential_interval"])
        c, b = packet["cluster"], self.base["cluster"]
        self.assertEqual(c["unit_sum_interval"], b["unit_sum_interval"])
        self.assertEqual(list(map(F, c["physical_sum_interval_before_coefficient_fibre"])),
                         [F(x)/4 for x in b["physical_sum_interval_before_coefficient_fibre"]])
        self.assertEqual(list(map(F, c["physical_d_sum_d_kappa_interval_before_coefficient_fibre"])),
                         [4*F(x) for x in b["physical_d_sum_d_kappa_interval_before_coefficient_fibre"]])
        self.assertEqual(packet["block_square_heat_trace_interval"], self.base["block_square_heat_trace_interval"])
        self.assertEqual(c["rank_after_coefficient_fibre"], 4)

    def test_strict_native_guard_rejections(self):
        changes = [("shift_radius", "8"), ("shift_radius", "9"), ("shift", "5"),
                   ("shift", 0), ("shift", "0/1"), ("response_radius", "30"),
                   ("boundary", "formal-robin"), ("weight_exponent", "2"),
                   ("trial_dimension", "5"), ("precision_bits", "25"),
                   ("heat_terms", "33")]
        for key, value in changes:
            with self.subTest(key=key, value=value):
                spec = r.fixture()
                spec["request"][key] = value
                with self.assertRaises(ValueError):
                    r.analysis(spec)
        spec = r.fixture()
        spec["request"]["supplied_outer_gap"] = "10"
        with self.assertRaises(ValueError):
            r.analysis(spec)
        spec = r.fixture()
        spec["metric"] = "evaluation-pullback"
        with self.assertRaises(ValueError):
            r.analysis(spec)

    def test_crossing_window_is_reported_not_assumed(self):
        spec = r.fixture()
        spec["request"]["shift_radius"] = "1"
        packet = r.analysis(spec)
        self.assertFalse(packet["internal_crossing"]["entire_enclosure_inside_shift_window"])
        self.assertGreater(F(packet["cluster"]["block_residual"]["outer_gap_lower"]), 0)


if __name__ == "__main__":
    unittest.main()
