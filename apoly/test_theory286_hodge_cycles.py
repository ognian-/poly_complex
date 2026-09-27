import unittest
import sympy as sp
from theory286_hodge import group_guard, coordinate_checks, fan_comparison, two_class_maps
from theory286_cycles import face_checks, closure_checks, boundary_checks, c, F2, U0, U1, W0, W1, S0, S1


class Theory286HodgeCyclesTests(unittest.TestCase):
    def test_actual_endpoint_equations(self):
        self.assertEqual(coordinate_checks()["weight_four_change_determinant"], "-2*I")

    def test_common_fan_not_just_rank(self):
        self.assertEqual(fan_comparison()["normalized_indices"], [1]*10)

    def test_delta_coset_and_full_projector(self):
        self.assertEqual(group_guard()[2], (6, 6, 4, 6))
        self.assertNotEqual(sp.expand(((1-sp.I)/2)**2), (1-sp.I)/2)

    def test_inclusion_and_contraction_are_distinct_maps(self):
        result = two_class_maps()
        self.assertEqual(result["contraction_rank"], 0)
        self.assertEqual(result["contraction_kernel_dimension"], 2)

    def test_all_faces_and_vertical_orders(self):
        faces, doubles, orders = face_checks()
        self.assertEqual(len(faces), 4)
        self.assertEqual(len(doubles["W2"]), 4)
        self.assertEqual(orders, [2, 2, 2])

    def test_collision_excess_does_not_cancel(self):
        limits = closure_checks()["flat_limit_B"]
        self.assertEqual(limits["s_infinity_face_surface"], 2)
        self.assertEqual(limits["w_zero_face_surface"], 1)

    def test_flat_and_face_multiplicities_differ(self):
        central = sp.factor_list(F2.subs(c, 0))[1]
        self.assertEqual([e for _, e in central], [1, 1, 1])
        face = F2.subs({S0: 1, S1: 0, W0: 0, W1: 1})
        self.assertEqual(face, -U1*c*c)

    def test_raw_vertical_boundary_is_retained(self):
        result = boundary_checks()
        self.assertEqual(result["vertical_correction"], -6)
        self.assertEqual(set(result["degenerate_on_total_space"]), {"Da", "Db", "V"})


if __name__ == "__main__":
    unittest.main()
