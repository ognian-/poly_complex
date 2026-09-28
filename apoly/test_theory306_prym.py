import unittest
from theory306_prym import checks, central_cohomology, determinant, exterior_matrix, monodromy_invariants, rank


class PrymLinearShadowTests(unittest.TestCase):
    def test_rational_elimination_and_empty_determinant(self):
        self.assertEqual(rank([[1, -1], [-1, 1]]), 1)
        self.assertEqual(rank([[2, 4], [1, 2]]), 1)
        self.assertEqual(determinant([]), 1)

    def test_all_exterior_monodromy_invariants(self):
        self.assertEqual(monodromy_invariants(), [1, 3, 4, 3, 1])

    def test_zero_monodromy_hostile_control(self):
        self.assertEqual(monodromy_invariants(False), [1, 4, 6, 4, 1])
        self.assertNotEqual(monodromy_invariants(False), central_cohomology()["trivial"])

    def test_central_character_decomposition(self):
        self.assertEqual(central_cohomology(), {
            "trivial": [1, 3, 4, 3, 1], "kappa_eta": [0, 0, 1, 2, 1],
            "total": [1, 3, 5, 5, 2]})

    def test_no_trivial_punctual_excess(self):
        self.assertEqual(checks()["trivial_punctual_excess"], [0] * 5)

    def test_inertia_numerical_guards(self):
        result = checks()
        self.assertEqual(result["unit_product"], "1")
        self.assertTrue(result["equivariant_difference"])
        self.assertEqual(result["difference_kernel_dimension"], 1)
        self.assertEqual(result["difference_cokernel_dimension"], 1)

    def test_exterior_guard_rejections(self):
        for k in (-1, 3, True, 0.5):
            with self.assertRaises(ValueError):
                exterior_matrix([[1, 0], [0, 1]], k)

    def test_computation_is_not_geometry_authority(self):
        result = checks()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertFalse(result["new_native_map_computed"])
        self.assertFalse(result["good_fibration_machine_proved"])


if __name__ == "__main__":
    unittest.main()
