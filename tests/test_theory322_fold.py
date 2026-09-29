"""Exact hostile tests for the actual relative cone and geometric corners."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"apoly"))
import theory322_fold as f


class ActualRelativeCones322(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = f.receive_packet(f.fixture())

    def test_named_real_pairs_and_exact_cone_cohomology(self):
        off, costar = self.result["finite_cones"]
        self.assertEqual(off["factor_dimensions"], [5, 12, 8, 1])
        self.assertEqual(off["cohomology_ranks"], [0, 0, 0, 0])
        self.assertEqual(costar["factor_dimensions"], [5, 13, 10, 1])
        self.assertEqual(costar["differential_ranks"], [5, 8, 1])
        self.assertEqual(costar["cohomology_ranks"], [0, 0, 1, 0])
        self.assertEqual(off["tensor_to_cech_basis_checks"], 26**3)
        self.assertEqual(costar["tensor_to_cech_basis_checks"], 29**3)
        self.assertIn((1, 2), f.BOUNDARY_BASIS["costar"])
        self.assertNotIn((1, 2), f.BOUNDARY_BASIS["off-face"])

    def test_cone_boundary_sign_from_literal_vertex(self):
        # D of bulk vertex includes restriction; D of boundary vertex has
        # minus simplicial coboundary. Omitting that minus violates D^2=0.
        bulk = {(0, (0,)): Q(1)}
        d = f.cone_d(bulk, "costar")
        self.assertEqual(d[(1, (0,))], 1)
        self.assertFalse(f.cone_d(d, "costar"))
        boundary_d = f.cone_d({(1, (0,)): Q(1)}, "costar")
        self.assertEqual(boundary_d[(1, (0, 1))], 1)
        self.assertEqual(boundary_d[(1, (0, 2))], 1)

    def test_gauge_boundary_component_not_silently_deleted(self):
        off, costar = self.result["instantiated_cones"]
        for receipt in (off, costar):
            self.assertEqual((receipt["chain_map_checks"], receipt["gauge_homotopy_checks"],
                              receipt["gauge_composition_checks"]), (81, 81, 27))
            axis = receipt["factor_gauge_data"][0]
            gauge = {(x["cell"][0], tuple(x["cell"][1])): Q(x["coefficient"]) for x in axis["gauges"][1]}
            self.assertEqual(gauge[(1, (0,))], Q(-27, 100))
            self.assertEqual(gauge[(1, (1,))], Q(9, 20))
            self.assertEqual(f.cone_d(gauge, receipt["stratum"]),
                             {(0, (1, 2, 4)): Q(1), **({(1, (1, 2)): Q(1)} if receipt["stratum"] == "costar" else {})})
            bulk_only = {x: c for x, c in gauge.items() if x[0] == 0}
            self.assertNotEqual(f.cone_d(bulk_only, receipt["stratum"]), f.cone_d(gauge, receipt["stratum"]))
        self.assertTrue(all(r["flux_defect_term_count"] == 0 for r in off["eight_corrections"]))
        self.assertTrue(all(r["flux_defect_term_count"] > 0 for r in costar["eight_corrections"][1:]))

    def test_relative_Thom_class_flux_and_exact_even_class_distinct(self):
        # The actual star V has boundary L contained in U. The dual cone
        # cycle is (V,-L), not (V,+L).
        self.assertEqual(f.boundary(f.V), f.L)
        self.assertFalse(f.boundary(f.L))
        self.assertEqual(f.pair_relative({(0, (1, 2, 4)): Q(1)}), 1)
        self.assertEqual(f.pair_relative({(1, (1, 2)): Q(1)}), -1)
        for s in f.cone_basis("costar"):
            if f.cone_degree(s) == 1:
                self.assertEqual(f.pair_relative(f.cone_d({s: Q(1)}, "costar")), 0)
        self.assertEqual(self.result["instantiated_cones"][1]["primitive_differential_pairing"], "0")
        self.assertTrue(self.result["full_costar_Thom_class_remains_nonzero"])

    def test_cech_sign_is_checked_against_a_separate_differential(self):
        cell = ((0, (0,)), (0, (0,)), (1, (0,)))
        v = {cell: Q(1)}
        self.assertEqual(f.to_cech(f.tensor_d(v, "costar")), f.cech_d(f.to_cech(v), "costar"))
        self.assertNotEqual(f.to_cech(f.tensor_d(v, "costar"), False), f.cech_d(f.to_cech(v, False), "costar"))
        cell = ((1, (0,)), (1, (0,)), (1, (0,)))
        self.assertEqual(f.to_cech({cell: Q(1)}), {((0, 1, 2), ((0,), (0,), (0,))): Q(1)})
        self.assertFalse(f.tensor_d(f.tensor_d({cell: Q(1)}, "costar"), "costar"))
        self.assertTrue(f.tensor_d(f.tensor_d({cell: Q(1)}, "costar", False), "costar", False))

    def test_all_eight_bulk_periods_and_coordinate_receivers_retained(self):
        for r in self.result["instantiated_cones"]:
            self.assertEqual(r["mixed_disk_link_periods"], ["1"]*8)
            self.assertEqual(r["link_coordinate_period_pairing"], [[int(i == j) for j in range(8)] for i in range(8)])
            self.assertEqual(r["eight_corrections"][-1]["corner_term_counts"][7], 64 if r["stratum"] == "costar" else 27)
            self.assertFalse(r["full_costar_Thom_primitive_claimed"])

    def test_actual_corner_AW_homotopy_and_restriction(self):
        r = self.result["stratified_integration_AW"]
        self.assertEqual(r["underlying_simplices"], 878)
        self.assertEqual([x["decorated_simplex_checks"] for x in r["checks"]], [2512, 4912])
        v = {((0,), ((0, 1, 0), (0, 2, 3))): Q(1)}
        rhs = f.add(v, f.scale(f.corner_SAW(v), -1))
        self.assertEqual(f.add(f.corner_boundary(f.corner_K(v)), f.corner_K(f.corner_boundary(v))), rhs)
        self.assertNotEqual(f.add(f.corner_boundary(f.corner_K(v, False)), f.corner_K(f.corner_boundary(v), False)), rhs)
        self.assertFalse(r["all_actual_product_simplices_checked"])
        self.assertFalse(r["intrinsic_nonproduct_support_retraction_claimed"])

    def test_filtration_shift_and_comparison_nonclaims(self):
        r = self.result["filtration_receipt"]
        self.assertEqual((r["bulk_cube_F"], r["boundary_shifted_cube_F"],
                          r["gauge_homotopy_boundary_shifted_F"], r["two_homotopy_boundary_shifted_F"]), (3, 3, 2, 1))
        self.assertFalse(r["old_unshifted_F3_cone_endpoints_claimed"])
        self.assertFalse(r["geometric_AW_K_preserves_F_claimed"])
        self.assertFalse(self.result["rational_filtered_or_mixed_Hodge_inverse"])
        self.assertFalse(self.result["real_strata_are_complex_subvarieties_claimed"])
        self.assertFalse(self.result["strict_relative_support_repaired_by_zero_bulk_restriction"])
        self.assertTrue(self.result["relative_support_defect_recorded_in_boundary_component"])

    def test_changed_metrics_and_cache_copy_isolation(self):
        p = f.fixture()
        p["edge_weights"] = [["2"]*4 for _ in range(3)]
        original = deepcopy(p)
        r = f.receive_packet(p)
        self.assertEqual(r["first_holomorphic_gauge"][0]["weighted_link_edge_integrals"], ["1/4"]*4)
        self.assertEqual(r["instantiated_cones"][1]["mixed_disk_link_periods"], ["1"]*8)
        r["finite_cones"][0]["cohomology_ranks"][0] = 999
        r["input"]["edge_weights"][0][0] = "99"
        self.assertEqual(p, original)
        self.assertEqual(f.finite_cone_checks("off-face")["cohomology_ranks"], [0, 0, 0, 0])

    def test_literal_guards_and_budget(self):
        for key, value in (("coefficient", "Q"), ("filtration", "unshifted-Hodge-F"),
                           ("receiver", "arbitrary-variety"), ("vertex_weights", [["1"]*4]*2)):
            p = f.fixture(); p[key] = value
            with self.assertRaises(ValueError):
                f.receive_packet(p)
        for value in (True, 1, "0", "-1", "2/2", "1.0", "1+1", str(2**128), "1/"+str(2**128), "1"*65):
            p = f.fixture(); p["edge_weights"][0][0] = value
            with self.assertRaises(ValueError):
                f.receive_packet(p)
        p = f.fixture(); p["mixed_Hodge_inverse"] = True
        with self.assertRaises(ValueError):
            f.receive_packet(p)
        p = f.fixture(); p["edge_weights"] = tuple(p["edge_weights"])
        with self.assertRaises(ValueError):
            f.receive_packet(p)


if __name__ == "__main__":
    unittest.main()
