import unittest
from apoly.theory292_work2 import auxiliary_surface_chain, monomial_corner_obstruction, multiplication_chain, native_charts, tame_vector


class NativeWork2SuccessorTests(unittest.TestCase):
    def test_actual_chart_cover(self):
        result = native_charts()
        self.assertEqual(result["stable_supports_covered"], 13)
        self.assertEqual(len(result["charts"]), 6)

    def test_residue_vector_not_only_detector(self):
        result = tame_vector()
        corrections = [r["curve"] for r in result["rows"] if r["constant_correction"] == "-1"]
        self.assertEqual(corrections, ["E_z", "D_z"])
        self.assertEqual(result["exact_order_over_C"], 2)
        self.assertFalse(result["explicit_filler_for_2Z_constructed"])

    def test_toric_graph_corner_obstruction(self):
        result = monomial_corner_obstruction((1, 0), (0, 1))
        self.assertEqual({r["curve"] for r in result["excess_faces"]}, {"D_z", "E_z"})
        self.assertFalse(monomial_corner_obstruction((2, -4), (3, 1))["admissible"])
        with self.assertRaises(ValueError):
            monomial_corner_obstruction((0, 0), (1, 0))

    def test_actual_admissible_surface_chain(self):
        self.assertTrue(auxiliary_surface_chain()["admissible"])
        self.assertFalse(auxiliary_surface_chain()["original_hexagon_filler"])
        for c, d in [(0, 1), (1, 0), (1, 1), (1.0, -1)]:
            with self.assertRaises(ValueError):
                auxiliary_surface_chain(c, d)

    def test_even_multiple_relation(self):
        result = multiplication_chain()
        self.assertTrue(result["admissible"])
        self.assertEqual(result["signed_six_edge_sum_boundary"], "Z_squared_characters - 2*Z")
        self.assertFalse(result["filler_for_2Z"])


if __name__ == "__main__":
    unittest.main()
