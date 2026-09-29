"""Independent hostile checks for the literal algebraic relative comparison."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"apoly"))
import theory323_fold as f


class RationalFilteredPair323(unittest.TestCase):
    def test_actual_source_topology_and_cone_maps(self):
        r = f.topology()
        self.assertEqual(r["dimensions"], [5, 13, 10, 1])
        self.assertEqual(r["ranks"], [5, 8, 1])
        self.assertEqual(r["relative_periods_z_r"], ["1", "-1"])
        self.assertFalse(r["pair_homotopy_equivalence_claimed"])

    def test_laurent_relations_at_all_service_exponents(self):
        self.assertGreater(f.laurent_checks(64)["basis_checks"], 500)
        for k in (-1000, -2, -1, 0, 1, 1000):
            v = {("g", k): Q(3, 7)}
            d = lambda x: f.extend(x, f.dr_cell)
            h = lambda x: f.extend(x, f.dr_h_cell)
            self.assertEqual(f.add(d(h(v)), h(d(v))), v)

    def test_residue_cannot_be_derivative_or_chart_coboundary(self):
        for k in range(-20, 21):
            self.assertEqual(f.dr_projection(f.dr_cell(("g", k))), 0)
        for k in range(20):
            self.assertEqual(f.dr_projection(f.dr_cell(("a0", k))), 0)
            self.assertEqual(f.dr_projection(f.dr_cell(("ai", -k-2))), 0)
        self.assertEqual(f.dr_projection({("b", -1): Q(1)}), 1)
        self.assertEqual(f.dr_h_cell(("b", -1)), {})

    def test_cech_sign_and_infinity_vanishing_are_not_optional(self):
        # D(g)= -dg cancels D(df0); the opposite sign has a defect.
        self.assertEqual(f.dr_cell(("f0", 2)), {("g", 2): -1, ("a0", 1): 2})
        self.assertFalse(f.extend(f.dr_cell(("f0", 2)), f.dr_cell))
        self.assertEqual(f.dr_cell(("fi", -1)), {("g", -1): 1, ("ai", -2): -1})
        for cell in (("fi", 0), ("ai", -1), ("f0", -1), ("a0", -1), ("g", True)):
            with self.assertRaises(ValueError):
                f.laurent_basis(*cell)

    def test_full_flux_tensor_contraction_and_orientation(self):
        for n in range(1, 4):
            r = f.tensor_checks(n)
            self.assertEqual(r["flux_tensor_period"], str((-1)**n))
            self.assertEqual(r["bulk_disk_link_periods"], ["1"]*(2**n))
            self.assertTrue(r["bulk_periods_are_source_side_auxiliary_data"])
            self.assertFalse(r["mixed_bulk_period_cube_transported_by_comparison"])
            self.assertFalse(r["bulk_test_chains_relabelled_relative_cycles"])
            for w in product("zr", repeat=n):
                self.assertEqual(f.k_projection({w: Q(1)}), (-1)**w.count("r"))
        self.assertEqual(f.kd_cell(("e", "e")),
                         {("z", "e"): 1, ("r", "e"): 1, ("e", "z"): -1, ("e", "r"): -1})
        self.assertEqual(f.kh_cell(("r", "r")), {("e", "r"): 1, ("z", "e"): -1})

    def test_old_filtration_obstruction_is_not_silently_repaired(self):
        r = f.receive_packet(f.fixture())
        self.assertTrue(r["old_F2_class_nonzero"])
        self.assertTrue(r["inherited_filtered_quasiisomorphism_obstructed"])
        self.assertEqual(r["flux_tensor"]["old_shifted_class_F_at_least"], 6)
        self.assertEqual(r["flux_tensor"]["new_Tate_F_jump"], 3)
        self.assertEqual(r["algebraic_comparison"]["cohomology_weight"], 2)
        self.assertEqual(r["algebraic_comparison"]["complex_weight_jump"], 0)
        self.assertFalse(r["flux_tensor"]["old_filtration_preserved"])
        # In old Gr_F^1, e maps isomorphically to z; old Gr_F^2
        # contains only the surviving r. New F^1 contains all of K.
        self.assertEqual(f.rank([[1]]), 1)
        self.assertEqual(f.rank([[1], [1]]), 1)
        self.assertEqual(f.k_projection({("r",): Q(1)}), -1)
        self.assertEqual(f.kd_cell(("r",)), {})

    def test_literal_guards_reject_coefficient_filtration_and_flux_shortcuts(self):
        for key, value in (("coefficient", "Q"), ("filtration", "inherited-Ftilde"),
                           ("retain_flux", False), ("retain_flux", 1),
                           ("comparison_period", "1"), ("orientation", "reversed"),
                           ("tensor_power", True), ("tensor_power", 4),
                           ("exponent_window", 65), ("exponent_window", 0),
                           ("source", "arbitrary-real-pair")):
            with self.assertRaises(ValueError):
                f.receive_packet({**f.fixture(), key: value})
        for p in (None, [], {}, {**f.fixture(), "promote": True}):
            with self.assertRaises(ValueError):
                f.receive_packet(p)

    def test_no_cache_alias_and_no_nonnative_authority(self):
        p = f.fixture(); original = deepcopy(p)
        r = f.receive_packet(p)
        r["input"]["retain_flux"] = False
        self.assertEqual(p, original)
        for key in ("full_costar_flux_killed", "multiplicative_DGA_comparison_claimed",
                    "inherited_whole_smooth_cone_is_mixed_Hodge_complex",
                    "arbitrary_smooth_forms_have_rational_integrals",
                    "geometric_carrier_homotopy_filtered", "native_categorical_Kahler_arrow"):
            self.assertIs(r[key], False)


if __name__ == "__main__":
    unittest.main()
