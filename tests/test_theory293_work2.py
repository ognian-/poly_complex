import unittest
from apoly.theory293_work2 import (add, complete_curve_face_receipt, evidence, filler_boundaries, graph,
                                  multiplication_boundary, scale,
                                  vertical_face_multiplicities)


class ExplicitNativeHexagonFillerTests(unittest.TestCase):
    def test_free_graph_chain_boundary(self):
        result = filler_boundaries()
        self.assertEqual(result["filler"], scale(2, result["Z"]))
        self.assertEqual(result["B"], add(result["Z"], result["constants"]))
        self.assertEqual(len(result["filler"]), 6)

    def test_constants_are_real_cycles(self):
        self.assertNotEqual(graph("L", -1), {})
        self.assertEqual(graph("L", 1), {})
        self.assertEqual(multiplication_boundary("L", -1, -1), graph("L", -1, -2))

    def test_vertical_cancellation_faces_retained(self):
        result = vertical_face_multiplicities(3, -2)
        self.assertEqual(result, {"first_zero": 3, "first_infinity": 2,
                                  "second_zero": 0, "second_infinity": 2})
        self.assertEqual(vertical_face_multiplicities(2, 2)["first_zero"], 4)
        with self.assertRaises(ValueError):
            vertical_face_multiplicities(0.5, 1)
        with self.assertRaises(ValueError):
            vertical_face_multiplicities(True, 1)

    def test_guards_and_honest_scope(self):
        result = evidence()
        self.assertTrue(result["explicit_integral_2Z_filler"])
        self.assertFalse(result["divisor_function_quotient_used_in_check"])
        self.assertFalse(result["original_primitive_Z_filled"])
        self.assertFalse(result["higher_q_or_all_157_native_seams_resolved"])
        for f, g in [(0, -1), (1, -1), (-1, 1)]:
            with self.assertRaises(ValueError):
                multiplication_boundary("L", f, g)

    def test_every_curve_correction_has_full_faces(self):
        result = complete_curve_face_receipt()
        self.assertEqual(len(result), 13)
        constants = [r for r in result if r["name"].startswith("constant_")]
        self.assertEqual(len(constants), 3)
        self.assertTrue(all(r["vertical_degenerate_faces"] == [] for r in constants))
        self.assertTrue(any(v["multiplicities_before_chain_coefficient"]["second_infinity"]
                            for r in result for v in r["vertical_degenerate_faces"]))


if __name__ == "__main__":
    unittest.main()
