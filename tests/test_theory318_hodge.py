import copy
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory318_hodge as h


class NativeBranch318(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = h.receive_packet(h.fixture())

    def test_actual_fields_maps_and_curve_branch(self):
        r = self.receipt
        self.assertEqual((r["base_absolute_degree"], r["c_fixing_base_absolute_degree"],
                          r["map_extension_absolute_degree"]), (4, 8, 16))
        self.assertTrue(r["quartic_irreducible_over_B"])
        self.assertEqual(r["literal_branch_transport_checks"], 4)
        self.assertTrue(r["wrong_return_sign_rejected"])
        self.assertEqual(r["elliptic_pointed_projector_origin"], {"q": "0", "R": "1", "field": "Q subset B"})

    def test_native_lower_base_obstruction_and_trace_sufficiency(self):
        r = self.receipt
        self.assertFalse(r["requested_class_representable_over_B"])
        self.assertTrue(r["requested_class_representable_over_K"])
        self.assertEqual(r["minimal_nonzero_class_degree_over_B"], 2)
        self.assertEqual(r["class_gram"], [[4096, 0], [0, 4096]])
        self.assertFalse(r["original_Chow_generator_descent_asserted"])

    def test_full_four_branch_actions(self):
        for a in range(4):
            p = h.fixture(); p["branch_power"] = a; p["combination"] = ["2", "-3/2"]
            r = h.receive_packet(p)
            self.assertEqual(r["selected_action_on_class"], ["2", "-3/2"] if a % 2 == 0 else ["-2", "3/2"])
        self.assertEqual(self.receipt["branch_table"][1]["channel_action"], [[0, -1], [1, 0]])

    def test_zero_is_not_a_nonzero_descent_obstruction(self):
        p = h.fixture(); p["combination"] = ["0", "0"]
        self.assertTrue(h.receive_packet(p)["requested_class_representable_over_B"])

    def test_literal_hostiles(self):
        for key, value in (("coefficient", "C"), ("receiver", "normalized-elliptic"),
                           ("branch_power", True), ("branch_power", 4),
                           ("combination", [1, "0"]), ("combination", ["2/2", "0"]),
                           ("claimed_descent", True)):
            p = h.fixture(); p[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                h.receive_packet(p)

    def test_wrong_raw_map_branch_is_rejected(self):
        p = h.fixture(); p["map_certificate"]["u"] = ["-7/9"]
        with self.assertRaises(ValueError):
            h.receive_packet(p)
        p = h.fixture(); p["map_certificate"]["differential_scalar"] = ["-1"]
        with self.assertRaises(ValueError):
            h.receive_packet(p)

    def test_copy_isolation(self):
        p = h.fixture(); r = h.receive_packet(p)
        r["input"]["combination"][0] = "999"
        r["branch_table"][1]["native_class_action"][0][0] = 999
        self.assertEqual(p["combination"], ["1", "0"])
        self.assertEqual(h.receive_packet(h.fixture())["branch_table"][1]["native_class_action"][0][0], -1)


if __name__ == "__main__":
    unittest.main()
