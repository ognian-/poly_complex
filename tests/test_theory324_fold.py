"""Hostile tests for a native relative MHC, not a renamed real cone."""
from copy import deepcopy
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"apoly"))
import theory324_fold as f


class NativeRelativePair324(unittest.TestCase):
    def test_all_service_exponents_and_gauges(self):
        for q in (Q(-64), Q(0), Q(1, 64), Q(1, 3), Q(1), Q(64)):
            self.assertGreater(f.laurent_checks(64, q)["basis_checks"], 500)

    def test_endpoint_restriction_and_cech_sign(self):
        self.assertEqual(f.d_cell(("f0", 0)), {("g", 0): -1, ("c0", 0): 1})
        self.assertEqual(f.d_cell(("fi", 0)), {("g", 0): 1, ("ci", 0): 1})
        self.assertEqual(f.d_cell(("g", 2)), {("b", 1): -2})
        self.assertEqual(f.fd_cell("e"), {"c0": 1, "ci": 1})
        for s in (("f0", -1), ("fi", 1), ("ai", -1), ("c0", 1), ("g", True)):
            with self.assertRaises(ValueError):
                f.basis(*s)

    def test_gauge_additivity_and_filtered_homotopy(self):
        p, q, r = Q(-2, 3), Q(1, 5), Q(3, 7)
        for cell in (("g", 0), ("g", 7), ("c0", 0), ("b", -1)):
            self.assertEqual(f.gauge_cell(cell, p, r),
                             f.add(f.gauge_cell(cell, p, q), f.gauge_cell(cell, q, r)))
        self.assertEqual(f.p_cell(("g", 0), Q(0)), {"c0": 1})
        self.assertEqual(f.p_cell(("g", 0), Q(1)), {"ci": -1})
        self.assertEqual(f.gauge_cell(("g", 0), Q(0), Q(1)), {"e": -1})

    def test_unbounded_laurent_formula_samples(self):
        for k in (-10000, -2, -1, 0, 1, 10000):
            v = {("g", k): Q(3, 11)}
            d = lambda x: f.extend(x, f.d_cell)
            h = lambda x: f.extend(x, lambda s: f.h_cell(s, Q(2, 3)))
            p = f.extend(v, lambda s: f.p_cell(s, Q(2, 3)))
            rhs = f.add(v, f.scale(f.extend(p, f.i_cell), -1))
            self.assertEqual(f.add(d(h(v)), h(d(v))), rhs)

    def test_weight_diagonal_pair_and_mixed_degrees_retained(self):
        r = f.receive_packet(f.fixture())
        self.assertEqual(r["finite_model"]["complex_W_levels"], [0, -1, -1, 0])
        self.assertEqual(r["cohomology"]["H1"]["weight"], 0)
        self.assertEqual(r["cohomology"]["H2"]["weight"], 2)
        self.assertTrue(r["weight_filtered_SDR_to_cohomology_obstructed"])
        self.assertFalse(r["kernel_naive_induced_weight_is_native"])
        self.assertTrue(r["old_Ftilde_obstruction_unchanged"])
        self.assertFalse(r["old_real_cone_algebraized"])

    def test_literal_hostiles_and_bounded_input(self):
        for key, value in (("coefficient", "Q"), ("comparison_period", "1"),
                           ("Hodge_filtration", "boundary-shifted-F"),
                           ("weight_filtration", "unshifted-W"),
                           ("retain_diagonal_pair", False), ("retain_diagonal_pair", 1),
                           ("old_real_cone_algebraized", True),
                           ("gauge_parameter", "2/6"), ("gauge_parameter", "1/65"),
                           ("gauge_parameter", "65"), ("gauge_parameter", "1/0"),
                           ("gauge_parameter", 0), ("exponent_window", True),
                           ("exponent_window", 0), ("exponent_window", 65)):
            with self.assertRaises(ValueError):
                f.receive_packet({**f.fixture(), key: value})
        for p in (None, [], {}, {**f.fixture(), "promote": True}):
            with self.assertRaises(ValueError):
                f.receive_packet(p)

    def test_actual_two_fibre_collision_and_no_uniform_isolation(self):
        r = f.local_fibre_checks()
        self.assertEqual(r["generic_nonzero_fibres"], {"t=1": "I2", "t=a": "I4", "t=a^2": "I2"})
        self.assertEqual(r["generic_singular_fibres_in_fixed_disk"], 2)
        self.assertEqual(r["central_singular_fibres_in_fixed_disk"], 1)
        for key in ("three_I2_collision", "uniform_one_fibre_disk_radius",
                    "single_fibre_wrapped_source_applies_to_generic_fixed_disk",
                    "degeneration_functor_constructed", "global_K3_category_equivalence"):
            self.assertIs(r[key], False)

    def test_output_is_not_alias_or_authority_escalation(self):
        p = f.fixture(); old = deepcopy(p)
        r = f.receive_packet(p); r["input"]["retain_diagonal_pair"] = False
        self.assertEqual(p, old)
        for key in ("arbitrary_smooth_gauge_homotopy_filtered",
                    "multiplicative_DGA_comparison_claimed", "native_categorical_Kahler_arrow"):
            self.assertIs(r[key], False)
        self.assertEqual(r["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
