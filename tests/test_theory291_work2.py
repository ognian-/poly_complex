import unittest
from apoly.theory291_work2 import generic_line_detector, inherited_cell_audit, stable_basepoint_audit


class NativeWork2Tests(unittest.TestCase):
    def test_actual_cell(self):
        result = inherited_cell_audit()
        self.assertEqual(result["cell_counts"], [6, 6, 1])
        self.assertEqual(result["vertex_double_boundary"], [0] * 6)

    def test_no_stable_basepoint(self):
        result = stable_basepoint_audit()
        self.assertEqual(result["basepoints_on_stable_locus"], 0)
        self.assertFalse(result["infinity_infinity_zero"]["stable"])

    def test_integral_obstruction(self):
        self.assertEqual(generic_line_detector()["signed_product"], "-1")
        self.assertEqual(generic_line_detector(orientation=-1)["signed_product"], "-1")

    def test_squared_character_loses_detector(self):
        result = generic_line_detector(edge_multiplicity=2)
        self.assertFalse(result["detector_nontrivial"])
        self.assertFalse(result["neutral_detector_implies_filler"])

    def test_guards(self):
        with self.assertRaises(ValueError):
            generic_line_detector(edge_multiplicity=0)
        with self.assertRaises(ValueError):
            generic_line_detector(orientation=0)


if __name__ == "__main__":
    unittest.main()
