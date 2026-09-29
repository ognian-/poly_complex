from copy import deepcopy
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory321_hodge as h


class Hodge321(unittest.TestCase):
    def test_gaussian_formula_and_marked_lattice(self):
        r = h.receive_packet(h.fixture())
        self.assertEqual(r["Chow_coordinates_C_gC"], [8, -1])
        self.assertEqual(r["four_channel_coefficients"], [6, -4, 3, -2])
        self.assertEqual(r["Gaussian_norm"], 65)
        self.assertEqual(r["marked_lattice_SNF"], [1, 65])

    def test_all_native_channels_and_zero_map(self):
        for left, right, expected in (([1, 0], [1, 0], [1, 0]), ([1, 0], [0, 1], [0, 1]),
                                      ([0, 1], [1, 0], [0, 1]), ([0, 1], [0, 1], [-1, 0]),
                                      ([0, 0], [4, 7], [0, 0]), ([1, -1], [1, -1], [0, -2])):
            p = h.fixture(); p["left_integers"] = left; p["right_integers"] = right
            self.assertEqual(h.receive_packet(p)["Chow_coordinates_C_gC"], expected)

    def test_integer_map_guards(self):
        for bad in ([True, 1], ["1", "0"], [0.5, 1], [1], [1, 2, 3], [2**129, 0]):
            p = h.fixture(); p["left_integers"] = bad
            with self.assertRaises(ValueError): h.receive_packet(p)
        for key, bad in (("winding", True), ("coefficient", "Z"), ("origin", ["0", "-1"]),
                         ("surface_orbit", [[2, 2, 2, 2]]), ("unknown", 0)):
            p = h.fixture(); p[key] = bad
            with self.assertRaises(ValueError): h.receive_packet(p)

    def test_kummer_boundaries_orientation_and_zero(self):
        p = h.fixture(); p["winding"] = -3
        r = h.receive_packet(p)
        self.assertEqual(r["higher_boundary_at_0"], [-24, 3])
        self.assertTrue(r["higher_singularity_nonzero"])
        self.assertEqual(r["higher_monodromy"], [[1, 0, -24], [0, 1, 3], [0, 0, 1]])
        p["winding"] = 0
        self.assertFalse(h.receive_packet(p)["higher_singularity_nonzero"])
        p["left_integers"] = [0, 0]
        self.assertEqual(h.receive_packet(p)["marked_lattice_SNF"], [0, 0])
        self.assertIsNone(h.receive_packet(p)["marked_lattice_index"])

    def test_actual_divisor_and_hodge_ceiling(self):
        r = h.cm_ceiling()
        self.assertEqual((r["NS_Q_rank"], r["H22_Q_rank"], r["divisor_product_rank"]), (16, 36, 36))
        self.assertEqual(len(r["basis_product_labels"]), 36)
        self.assertEqual(r["actual_pair_surface_count"], 120)
        self.assertEqual(r["coordinate_product_rank"], 6)
        self.assertEqual(r["nondivisor_Hodge_quotient_dimension"], 0)

    def test_finite_quarter_turn_is_not_hodge_torus(self):
        r = h.cm_ceiling()
        self.assertEqual(r["quarter_turn_fixed_H4_rank"], 38)
        self.assertEqual(r["quarter_turn_false_positive_rank"], 2)
        self.assertEqual(len(r["quarter_turn_extra_ReOmega"]), 8)
        self.assertEqual(len(r["quarter_turn_extra_ImOmega"]), 8)

    def test_authority_and_copy_isolation(self):
        p = h.fixture(); r = h.receive_packet(p)
        for key in ("DB_zero_cycle_detected", "ambient_integral_Chow_claim", "fractional_map_coefficients_allowed"):
            self.assertFalse(r[key])
        self.assertEqual(r["new_independent_native_Hodge_classes"], 0)
        r["input"]["origin"][0] = "999"
        self.assertEqual(p, h.fixture())
        c = h.cm_ceiling(); c["divisor_classes"][0]["name"] = "bad"
        self.assertEqual(h.cm_ceiling()["divisor_classes"][0]["name"], "h1")


if __name__ == "__main__":
    unittest.main()
