import copy
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory319_hodge as h


class ChangedIsogeny319(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = h.receive_packet(h.fixture())

    def test_actual_maps_and_essential_translation(self):
        r = self.receipt
        self.assertEqual(r["literal_dual_composition_checks"], 2)
        self.assertEqual(r["literal_channel_addition_checks"], 2)
        self.assertEqual(r["literal_composite_checks"], 2)
        self.assertTrue(r["missing_translation_rejected"])
        self.assertEqual([x["map_degree"] for x in r["checked_raw_maps"]], [1, 2])

    def test_changed_parameter_not_fixed_base_galois_action(self):
        r = self.receipt
        self.assertEqual((r["old_u"], r["changed_u"]), ("7/9", "-7/9"))
        self.assertEqual((r["old_cubic_j"], r["changed_cubic_j"]), (1728, 287496))
        self.assertFalse(r["c_to_ic_is_B_field_automorphism"])

    def test_both_side_native_class_and_gram(self):
        r = self.receipt
        self.assertEqual(r["native_class_action"], [["0", "2"], ["-2", "0"]])
        self.assertEqual(r["selected_class_in_old_basis"], ["0", "-2"])
        self.assertEqual(r["new_class_gram"], [["16384", "0"], ["0", "16384"]])
        self.assertEqual(r["marked_basis_determinant"], "4")

    def test_either_single_side_and_linear_combinations(self):
        for side in ("left", "right"):
            p = h.fixture(); p["changed_sides"] = side; p["combination"] = ["2", "-3/2"]
            r = h.receive_packet(p)
            self.assertEqual(r["selected_class_in_old_basis"], ["1/2", "-7/2"])
            self.assertEqual(r["new_class_gram"], [["8192", "0"], ["0", "8192"]])
            self.assertEqual(r["marked_basis_determinant"], "2")
            self.assertEqual(r["changed_map_degrees"], [2, 1] if side == "left" else [1, 2])

    def test_Chow_class_and_descent_boundaries(self):
        r = self.receipt
        self.assertTrue(r["Chow_four_channel_transport"])
        self.assertFalse(r["Chow_two_channel_reduction_asserted"])
        self.assertFalse(r["integral_saturation_asserted"])
        self.assertFalse(r["requested_class_representable_over_B"])
        self.assertEqual(r["new_independent_Hodge_classes"], 0)
        p = h.fixture(); p["combination"] = ["0", "0"]
        self.assertTrue(h.receive_packet(p)["requested_class_representable_over_B"])

    def test_strict_hostiles(self):
        for key, value in (("coefficient", "C"), ("receiver", "normalized-product"),
                           ("changed_sides", True), ("changed_sides", "neither"),
                           ("combination", [1, "0"]), ("combination", ["2/2", "0"]),
                           ("claims_Chow_descent", True)):
            p = h.fixture(); p[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                h.receive_packet(p)

    def test_wrong_old_map_or_root_branch_rejected(self):
        p = h.fixture(); p["changed_map"] = copy.deepcopy(p["old_map"])
        with self.assertRaises(ValueError): h.receive_packet(p)
        p = h.fixture(); p["changed_map"]["u"] = ["7/9"]
        with self.assertRaises(ValueError): h.receive_packet(p)
        p = h.fixture(); p["changed_map"]["differential_scalar"] = ["-1"]
        with self.assertRaises(ValueError): h.receive_packet(p)

    def test_copy_isolation(self):
        p = h.fixture(); r = h.receive_packet(p)
        r["input"]["changed_map"]["u"][0] = "999"
        r["channel_matrix_columns"][0][0] = 999
        self.assertEqual(p["changed_map"]["u"], ["-7/9"])
        self.assertEqual(h.receive_packet(h.fixture())["channel_matrix_columns"][0][0], 1)


if __name__ == "__main__":
    unittest.main()
