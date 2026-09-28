import unittest

import sympy as s

from apoly.theory298_geometry import (
    descent_audit, marked_graph_audit, non_tate_receiver_audit,
    pham_calibration_audit, plane_lattice_audit, plane_pham_pairing,
    primitive_plane_gram, saturation_coordinates,
)


class Theory298GeometryTests(unittest.TestCase):
    def test_actual_CI_Fourier_calibration(self):
        audit = pham_calibration_audit()
        self.assertEqual(len(audit["Pham_plane_intersections"]), 8)
        self.assertEqual(plane_pham_pairing((0, 0, 0)), 1)
        self.assertEqual(plane_pham_pairing((7, 7, 1)), -1)
        self.assertEqual(plane_pham_pairing((1, 0, 0), (1, 0, 0, 0, 0)), 1)

    def test_lattice_discriminants_and_quotient(self):
        audit = plane_lattice_audit()
        self.assertEqual(audit["K_Gram_determinant_log2"], 1623)
        self.assertEqual(audit["K_over_D_invariants"], {8: 108, 64: 19})
        self.assertEqual(primitive_plane_gram((0, 0, 0), (0, 0, 0)), s.Rational(343, 8))
        self.assertEqual(primitive_plane_gram((0, 0, 0), (1, 1, 1)), s.Rational(-1, 8))

    def test_saturation_is_not_projection(self):
        v = [0]*343
        v[0] = 1
        self.assertTrue(saturation_coordinates(v)["in_projected_plane_module"])
        self.assertFalse(saturation_coordinates(v)["in_integral_Betti_lattice"])
        v[0] = 8
        self.assertTrue(saturation_coordinates(v)["in_integral_Betti_lattice"])
        v[0], v[1] = 1, -1
        self.assertTrue(saturation_coordinates(v)["in_integral_Betti_lattice"])
        v[0], v[1] = s.Rational(1, 2), s.Rational(-1, 2)
        self.assertFalse(saturation_coordinates(v)["in_integral_Betti_lattice"])

    def test_root_monodromy_and_trace(self):
        audit = descent_audit()
        self.assertEqual(audit["global_flat_invariant_rank_in_both_zero"], 0)
        self.assertFalse(audit["labelled_cycles_descend_individually"])

    def test_actual_isotrivial_nonTate_constructor(self):
        audit = non_tate_receiver_audit()
        self.assertEqual(audit["native_rank"], 8)
        self.assertEqual(audit["remaining_nonTate_projector_rank"], 4528)
        self.assertEqual(audit["explicit_cycle_count_spanning"], 8)
        self.assertFalse(audit["universal_nonTate_algebraicity_claimed"])

    def test_graph_nonvanishing_is_not_numeric_calibration(self):
        for m, degree in ((1, 3), (2, 6)):
            audit = marked_graph_audit(m)
            self.assertEqual(audit["degree"], degree)
            self.assertTrue(audit["chosen_pair_spanning_proved"])
            self.assertFalse(audit["ABCD_columns_computed"])
            self.assertIsNone(audit["actual_a_b_values"])

    def test_hostile_exact_input_boundaries(self):
        for entry in (True, 0.5, 1j, s.sqrt(2)):
            with self.assertRaises(ValueError):
                saturation_coordinates([entry]+[0]*342)
        for labels in ((True, 0, 0), (8, 0, 0), [0, 0, 0], (0, 0)):
            with self.assertRaises(ValueError):
                plane_pham_pairing(labels)
        for m in (True, 1.0, 0, 3):
            with self.assertRaises(ValueError):
                marked_graph_audit(m)


if __name__ == "__main__":
    unittest.main()
