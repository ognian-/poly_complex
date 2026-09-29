"""Independent exact tests of the actual triple-overlap period receiver."""
from copy import deepcopy
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory320_fold as f


class TripleLinkFold320(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = f.receive_packet(f.fixture())

    def test_actual_link_and_all_degree_periods(self):
        r = self.result["geometry"]
        self.assertEqual(r["link_vertices_in_positive_order"], [0, 3, 1, 2])
        self.assertEqual(r["simplicial_f_vector"], [64, 448, 768, 384])
        self.assertEqual(r["coordinate_period_pairing"], [[int(i == j) for j in range(8)] for i in range(8)])
        self.assertTrue(r["inside_Theory319_nonproduct_support"])
        self.assertTrue(r["equals_Theory319_terminal_overlap_cycle"])

    def test_explicit_simplicial_homotopy_not_name_only(self):
        r = self.result["geometry"]
        self.assertEqual(r["explicit_simplicial_homotopy_checks"], 1664)
        # A diagonal edge is not itself the cubical staircase selected by AW.
        simplex = ((0, 0, 0), (3, 3, 0))
        defect = f.plus({simplex: 1}, f.times(f.shuffle(f.alexander_whitney(simplex)), -1))
        self.assertTrue(defect)
        self.assertTrue(f.simplex_homotopy(simplex))
        self.assertEqual(f.boundary(f.simplex_homotopy(simplex)), defect)

    def test_circle_weighted_harmonics_and_gauge(self):
        c = f.circle([Q(1), Q(2), Q(3), Q(4)], [Q(1), Q(2), Q(3), Q(4)])
        self.assertEqual(c["i"][1], [Q(12,25), Q(6,25), Q(4,25), Q(3,25)])
        self.assertEqual(c["g"], (Q(10), Q(12,25)))
        self.assertEqual(sum(c["i"][1]), 1)
        for column in zip(*c["h"]):
            self.assertEqual(sum(x*y for x,y in zip(c["a"], column)), 0)
        uniform = [Q(1,4)]*4
        energy = sum(w*x*x for w,x in zip(c["w"], uniform))
        self.assertEqual(energy, Q(5,8))
        self.assertGreater(energy, c["g"][1])

    def test_addressed_arc_fold_matches_theory319_period_metric(self):
        c = f.circle([Q(1)]*4, [Q(1), Q(2), Q(3), Q(4)])
        r = f.addressed_arc_comparison(c)
        self.assertEqual(r["edge_metric"], [["12/7", "0"], ["0", "2/3"]])
        self.assertEqual(r["period_metric"], "12/25")
        self.assertNotEqual(r["vertex_metric"][0][1], "0")
        self.assertEqual(r["F1"], [["0", "0", "-1", "-1"], ["1", "1", "0", "0"]])
        from theory319_fold import fixture, receive_packet
        p = fixture(); p["edge_labels"] = ["lower", "upper"]
        p["edge_weights"] = ["12/7", "2/3"]
        p["edge_values"] = ["0", "1"]
        old = receive_packet(p)
        self.assertEqual(old["transported_metric"][1][1], r["period_metric"])

    def test_tensor_contraction_and_koszul_hostile(self):
        r = self.result["tensor"]
        self.assertEqual(r["basis_checks"], 512)
        self.assertEqual(r["cohomology_ranks"], [1, 3, 3, 1])
        self.assertTrue(r["dH_plus_Hd_equals_identity_minus_P"])
        self.assertTrue(r["H_squared_zero"])
        self.assertGreater(r["koszul_hostile"]["nonzero_defect_terms"], 0)
        self.assertFalse(r["canonical_tensor_Green_homotopy_claimed"])

    def test_harmonic_metric_and_trace_are_distinct(self):
        self.assertEqual(self.result["harmonic_metric_diagonal"],
                         ["64", "192/25", "960/77", "16/3", "576/385", "16/25", "80/77", "48/385"])
        self.assertEqual(self.result["source_corner_cohomology_trace_dimensions"], [1024,3072,3072,1024])
        self.assertEqual(self.result["law_target_cohomology_trace_dimensions"], [2,6,6,2])
        self.assertFalse(self.result["metric_weights_are_trace_multiplicities"])
        self.assertNotEqual(self.result["harmonic_metric_diagonal"], ["1"]*8)
        self.assertEqual(self.result["bare_point_collapse_loses_positive_degree_rank"], 7)

    def test_full_actual_correction_cube_and_boundary_flux(self):
        c = self.result["correction_cube"]
        self.assertTrue(c["all_seven_corrections_transported"])
        self.assertTrue(c["all_cube_and_homotopy_equations_checked"])
        self.assertEqual(c["actual_mixed_disk_link_periods"], ["1"]*8)
        self.assertEqual(c["three_boundary_fluxes"], ["1"]*3)
        self.assertEqual(c["terminal_period"], 1)
        self.assertTrue(c["Thom_cochains_unchanged"])
        self.assertFalse(c["primitive_edge_support_unchanged_claimed"])
        self.assertEqual(len(c["equations"]), 8)
        self.assertGreater(c["equations"][-1]["homotopy_terms"], 0)

    def test_law_parenthesizations_not_erased(self):
        self.assertTrue(self.result["all_five_parenthesized_maps_intertwine"])
        self.assertFalse(self.result["ordinary_associativity_claimed"])
        self.assertFalse(self.result["retained_law"]["ordinary_composites_equal_at_input"])

    def test_changed_metric_and_signed_coordinates(self):
        p = f.fixture()
        p["vertex_weights"] = [["1", "2", "3", "4"]]*3
        p["edge_weights"] = [["2"]*4]*3
        p["harmonic_coordinates"] = ["0", "0", "0", "0", "0", "0", "0", "-3/2"]
        r = f.receive_packet(p)
        self.assertEqual(r["harmonic_metric_diagonal"], ["1000", "50", "50", "50", "5/2", "5/2", "5/2", "1/8"])
        self.assertEqual(r["harmonic_energy"], "9/32")
        self.assertEqual(r["harmonic_coordinates"][-1], "-3/2")

    def test_strict_schema_and_metric_guards(self):
        for field, value in [("receiver", "arbitrary-torus"), ("coefficient", "Z"),
                             ("harmonic_coordinates", ["0"]*7),
                             ("vertex_weights", [["1"]*4]*2)]:
            p = f.fixture(); p[field] = value
            with self.assertRaises(ValueError): f.receive_packet(p)
        for value in ["0", "-1", "2/2", True, 1, "1.0"]:
            p = f.fixture(); p["edge_weights"][0][0] = value
            with self.assertRaises(ValueError): f.receive_packet(p)
        p = f.fixture(); p["full_DB_comparison"] = True
        with self.assertRaises(ValueError): f.receive_packet(p)
        p = f.fixture(); p["corner"]["coefficient_indices"] = [1,2,1,1]
        with self.assertRaisesRegex(ValueError, "nonzero"): f.receive_packet(p)

    def test_copy_isolation(self):
        p = f.fixture(); original = deepcopy(p)
        r = f.receive_packet(p)
        r["input"]["edge_weights"][0][0] = "99"
        r["geometry"]["coordinate_period_pairing"][0][0] = 99
        self.assertEqual(p, original)
        self.assertEqual(f.receive_packet(p)["geometry"]["coordinate_period_pairing"][0][0], 1)


if __name__ == "__main__":
    unittest.main()
