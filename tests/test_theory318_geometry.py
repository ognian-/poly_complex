import copy
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory318_geometry as g


class SupportedGeometry318(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = g.receive_packet(g.fixture())

    def test_nonproduct_surface_and_nonzero_ordinary_boundary(self):
        r = self.receipt
        self.assertEqual(r["nonproduct_chain_top_simplices"], 11520)
        self.assertEqual(r["ordinary_boundary_simplices"], 1152)
        self.assertTrue(r["ordinary_boundary_nonzero"])
        self.assertTrue(r["boundary_squared_zero"])

    def test_delta_admissibility_and_actual_double_faces(self):
        r = self.receipt
        self.assertEqual(len(r["admissibility_checks"]), 26)
        self.assertEqual(r["double_face_order_checks"], 12)
        self.assertEqual(r["nonempty_double_intersection_count"], 8)
        self.assertEqual(r["relative_deleted_support_checks"], 6)
        self.assertTrue(r["triple_intersections_empty"])
        for row in r["admissibility_checks"]:
            codim = len(row["faces"])
            self.assertTrue(row["chain_dimension"] < 0 or row["chain_dimension"] <= 4 - 2 * codim)
            self.assertTrue(row["boundary_dimension"] < 0 or row["boundary_dimension"] <= 3 - 2 * codim)

    def test_supported_cech_obstruction_retains_period(self):
        for r in self.receipt["supported_Cech_receipts"]:
            self.assertEqual(r["global_Thom_period"], 1)
            self.assertEqual(r["Cech_overlap_period"], 1)
            self.assertTrue(r["local_d_eta_equals_Thom"])
            self.assertFalse(r["closed_sphere_global_primitive_exists"])

    def test_puncture_changes_absolute_but_not_relative_exactness(self):
        for r in self.receipt["supported_Cech_receipts"]:
            p = r["punctured_disk_comparison"]
            self.assertTrue(p["absolute_primitive_exists"])
            self.assertTrue(p["d_eta_equals_Thom_on_punctured_disk"])
            self.assertEqual(p["oriented_boundary_flux"], 1)
            self.assertFalse(p["primitive_vanishing_on_boundary_exists"])

    def test_closed_and_punctured_chains_have_correct_faces(self):
        chain = g.surface_chain(True)
        bd = g.boundary(chain)
        for axis in range(3):
            for pole in (4, 5):
                image = g.cap(chain, axis, pole)
                self.assertEqual(g.boundary(image), g.cap(bd, axis, pole))
                self.assertEqual(len(image), 48 if axis < 2 else 40)

    def test_orientation_multiplicity_is_retained(self):
        p = g.fixture(); p["multiplicity"] = -3
        r = g.receive_packet(p)
        self.assertEqual(r["divisor_and_Cech_periods_scaled"], [-3] * 4)
        self.assertNotEqual(r["represented_chain_sha256"], r["nonproduct_chain_sha256"])

    def test_literal_hostiles(self):
        for key, value in (("coefficient", "Q"), ("receiver", "nested-simplex"),
                           ("endpoints", [[0, 0], [1, 2], [3, 4]]),
                           ("endpoints", [[False, 2], [1, 2], [3, 4]]),
                           ("multiplicity", True), ("multiplicity", 0),
                           ("multiplicity", 11), ("claimed_exact", True)):
            p = g.fixture(); p[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                g.receive_packet(p)

    def test_outputs_are_copy_isolated(self):
        p = g.fixture(); r = g.receive_packet(p)
        r["input"]["endpoints"][0][0] = 99
        r["supported_Cech_receipts"][0]["Cech_overlap_period"] = 99
        self.assertEqual(p["endpoints"][0][0], 0)
        self.assertEqual(g.receive_packet(g.fixture())["supported_Cech_receipts"][0]["Cech_overlap_period"], 1)


if __name__ == "__main__":
    unittest.main()
