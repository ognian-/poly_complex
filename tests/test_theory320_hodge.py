from copy import deepcopy
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory320_hodge as h


class NativeChow320(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = h.evidence()

    def test_literal_deck_and_essential_translation(self):
        r = self.receipt
        self.assertEqual(r["literal_deck_checks"], 2)
        self.assertEqual(r["literal_translation_order_checks"], 2)
        self.assertEqual(r["literal_pointed_inversion_checks"], 2)
        self.assertTrue(r["dropped_translation_hostile_rejected"])

    def test_complete_group_ring_not_cohomological_surrogate(self):
        r = self.receipt
        self.assertEqual(r["surface_group_order"], 512)
        self.assertEqual(r["surface_projector_support"], 256)
        for key in ("exact_group_ring_projector_idempotent",
                    "exact_group_ring_projector_self_transpose",
                    "exact_group_ring_A_equals_B_on_projector",
                    "exact_group_ring_A_square_minus_identity"):
            self.assertTrue(r[key])

    def test_each_of_three_chow_relations(self):
        for coeff in (["0", "-1", "1", "0"], ["1", "0", "0", "1"]):
            p = h.fixture(); p["channel_coefficients"] = coeff
            self.assertEqual(h.receive_packet(p)["selected_Chow_coordinates"], ["0", "0"])
        self.assertEqual(self.receipt["Chow_residuals_D1_D2_D3_R"], ["0"]*4)
        self.assertEqual(self.receipt["selected_Chow_coordinates"], ["0", "-2"])

    def test_actual_changed_chow_basis(self):
        self.assertEqual(self.receipt["changed_generator_Chow_action"], [["0", "2"], ["-2", "0"]])
        for side in ("left", "right"):
            p = h.fixture(); p["changed_sides"] = side
            self.assertEqual(h.receive_packet(p)["changed_generator_Chow_action"], [["1", "1"], ["-1", "1"]])

    def test_marked_snf_not_ambient_integrality(self):
        self.assertEqual(self.receipt["marked_Z_span_single_change_SNF"], ["1", "2"])
        self.assertEqual(self.receipt["marked_Z_span_both_change_SNF"], ["2", "2"])
        self.assertFalse(self.receipt["ambient_integral_saturation_asserted"])
        self.assertFalse(self.receipt["integral_Chow_equality_asserted"])

    def test_authority_boundary(self):
        self.assertFalse(self.receipt["Betti_faithfulness_required"])
        self.assertFalse(self.receipt["native_Chow_pullback_inverse_required"])
        self.assertTrue(self.receipt["proof_happens_before_native_push"])
        self.assertEqual(self.receipt["new_independent_Hodge_classes"], 0)
        self.assertEqual(self.receipt["automatic_promotions"], 0)

    def test_strict_metadata_origin_projector_and_coefficients(self):
        for key, value in (("coefficient", "Z"), ("receiver", "normalized-product"),
                           ("origin", ["0", "-1"]), ("surface_orbit", [[2, 2, 2, 2]]),
                           ("channel_coefficients", ["2/2", "0", "0", "0"]),
                           ("channel_coefficients", [True, "0", "0", "0"]),
                           ("changed_sides", True), ("claims_Chow_faithfulness", True)):
            p = h.fixture(); p[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError): h.receive_packet(p)
        p = h.fixture(); p["old_map"]["u"] = ["-7/9"]
        with self.assertRaises(ValueError): h.receive_packet(p)

    def test_copy_isolation(self):
        p = h.fixture(); r = h.receive_packet(p)
        r["input"]["origin"][0] = "999"
        r["four_channel_reduction"][0][0] = "999"
        self.assertEqual(p, h.fixture())
        self.assertEqual(h.evidence()["four_channel_reduction"][0][0], "1")


if __name__ == "__main__":
    unittest.main()
