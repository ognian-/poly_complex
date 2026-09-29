"""Independent exact checks for the smooth disk/product comparison receipt."""
from copy import deepcopy
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory321_fold as f


class SmoothFilteredCube321(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = f.receive_packet(f.fixture())

    def test_actual_support_separation_and_stokes_integrals(self):
        r = self.result["support"]
        self.assertEqual(r["support_disk_radius_squared"], "1/1000")
        self.assertEqual(min(Q(row["distance_squared"]) for row in r["other_edge_distance_squared"]), Q(1, 8))
        self.assertEqual(r["edge_count"], 9)
        self.assertEqual(r["triangle_integrals_by_Stokes"], ["0", "0", "0", "1", "0"])
        self.assertTrue(r["off_face_neighborhood_disjoint"])
        self.assertTrue(r["divisor_point_outside_tube"])
        self.assertFalse(self.result["smooth_form_equals_supported_divisor_current"])

    def test_holomorphic_interpolation_arbitrary_values(self):
        values = [Q(3, 2), Q(-7), Q(11, 9), Q(0), Q(8)]
        p = f.interpolate(values)
        self.assertEqual(len(p), 5)
        self.assertEqual([f.peval(p, z) for z in f.POINTS], [(a, Q(0)) for a in values])
        with self.assertRaises(ValueError):
            f.interpolate(values[:-1])

    def test_actual_weighted_edge_integrals(self):
        r = self.result["first_gauge"][0]
        self.assertEqual(r["weighted_link_edge_integrals"], ["12/25", "6/25", "4/25", "3/25"])
        self.assertEqual(r["vertex_potentials"], ["27/100", "-9/20", "39/100", "-21/100", "0"])
        self.assertEqual(r["phi_at_origin"], ["0", "0"])
        p = [tuple(Q(x) for x in pair) for pair in r["holomorphic_coefficients_Qi"]]
        for edge, corrected in zip(r["disk_edge_order"], r["corrected_disk_edge_integrals"]):
            u, v = edge
            value = f.zadd(f.peval(p, f.POINTS[v]), f.zneg(f.peval(p, f.POINTS[u])))
            self.assertEqual(value, (Q(tuple(edge) == (1, 2))-Q(corrected), Q(0)))

    def test_all_corrections_and_higher_gauge_comparison(self):
        r = self.result["universal"]
        self.assertEqual((r["cube_checks"], r["one_homotopy_checks"], r["two_homotopy_checks"]), (24, 24, 8))
        self.assertEqual(r["equations"][-1]["two_homotopy_terms"], 10)
        self.assertTrue(r["wrong_two_homotopy_sign_rejected"])
        c = f.gauge_two_homotopy((0, 1))
        self.assertEqual(c, {("a", "a", "T"): Q(1), ("b", "a", "T"): Q(-1)})
        self.assertFalse(f.differential(f.differential(f.cube((0, 1, 2), 2))))

    def test_filtration_and_relative_guards_not_relabeled(self):
        r = self.result["universal"]
        self.assertTrue(r["endpoint_forms_in_F3"])
        self.assertFalse(r["real_parameter_homotopy_preserves_F3"])
        self.assertEqual(r["holomorphic_parameter_dt_F"], 1)
        self.assertEqual(r["real_parameter_dt_F"], 0)
        B = f.gauge_homotopy((0, 1, 2), 0, 1)
        C = f.gauge_two_homotopy((0, 1, 2))
        self.assertTrue(B and C)
        self.assertEqual({sum(f.FIL[x] for x in word) for word in B}, {2})
        self.assertEqual({sum(f.FIL[x] for x in word) for word in C}, {1})
        self.assertFalse(self.result["all_gauged_corrections_costar_relative"])
        self.assertFalse(self.result["gauge_homotopies_costar_relative"])

    def test_actual_chain_comparison_and_bounded_check_counts(self):
        r = self.result["comparison"]
        self.assertEqual(r["all_disk_tensor_cells_checked"], 6859)
        self.assertEqual(r["AW_and_carrier_simplex_checks"], 6541)
        self.assertFalse(r["all_simplex_K_checks_claimed"])
        s = ((0, 0, 0), (1, 1, 0))
        self.assertEqual(f.boundary(f.carrier_homotopy(s)),
                         f.add({s: 1}, f.scale(f.shuffle(f.aw(s)), -1)))
        self.assertFalse(self.result["carrier_K_preserves_nonproduct_support_claimed"])

    def test_wedge_is_not_AW_product(self):
        r = f.wedge_AW_hostile()
        self.assertEqual(r["integrated_wedge"], "2")
        self.assertEqual(r["AW_product_of_integrals"], "4")
        self.assertFalse(self.result["comparison"]["strict_multiplicative_integration"])

    def test_all_periods_and_relative_boundary_obstruction_retained(self):
        self.assertEqual(self.result["mixed_disk_link_periods"], ["1"]*8)
        self.assertEqual(self.result["nonproduct_boundary_fluxes"], ["1"]*3)
        self.assertEqual(self.result["link_coordinate_period_pairing"],
                         [[int(i == j) for j in range(8)] for i in range(8)])
        self.assertTrue(self.result["real_boundary_filtered_pair"])
        self.assertFalse(self.result["rational_mixed_Hodge_or_Deligne_comparison"])
        self.assertFalse(self.result["continuous_form_harmonicity_claimed"])

    def test_changed_positive_weights_and_copy_isolation(self):
        p = f.fixture()
        p["edge_weights"] = [["2"]*4 for _ in range(3)]
        before = deepcopy(p)
        r = f.receive_packet(p)
        self.assertEqual(r["first_gauge"][0]["weighted_link_edge_integrals"], ["1/4"]*4)
        r["comparison"]["wedge_AW_hostile"]["integrated_wedge"] = "999"
        r["input"]["edge_weights"][0][0] = "99"
        self.assertEqual(p, before)
        self.assertEqual(f.receive_packet(p)["comparison"]["wedge_AW_hostile"]["integrated_wedge"], "2")

    def test_strict_guards(self):
        for field, value in (("coefficient", "Q"), ("receiver", "arbitrary-variety"),
                             ("vertex_weights", [["1"]*4]*2)):
            p = f.fixture(); p[field] = value
            with self.assertRaises(ValueError):
                f.receive_packet(p)
        for value in ("0", "-1", "2/2", True, 1, "1.0"):
            p = f.fixture(); p["edge_weights"][0][0] = value
            with self.assertRaises(ValueError):
                f.receive_packet(p)
        p = f.fixture(); p["full_DB_comparison"] = True
        with self.assertRaises(ValueError):
            f.receive_packet(p)


if __name__ == "__main__":
    unittest.main()
