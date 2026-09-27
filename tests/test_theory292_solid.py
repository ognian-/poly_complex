import unittest
import sympy as sp
from apoly.theory292_solid import basis, finite_receiver, formal_series_audit, tower_guard, truncate, truncation_audit


class CompatibleTowerTests(unittest.TestCase):
    def test_all_receiver_layers(self):
        for n in range(1, 5):
            self.assertEqual(finite_receiver(n)["conormal_layer_dimensions_over_Omega"], list(range(n, 0, -1)))

    def test_compatible_maps(self):
        self.assertTrue(truncation_audit()["full_matrix_algebra_hostile_rejected"])

    def test_formal_series(self):
        self.assertTrue(formal_series_audit()["first_nonzero_coefficient_detected"])

    def test_guard_and_scope(self):
        good = (True, "algebraic-closure-of-actual-H", "ordinary-pro-discrete")
        self.assertTrue(tower_guard(*good))
        for args in [(False, good[1], good[2]), (True, "Q", good[2]), (True, good[1], "solid")]:
            with self.assertRaises(ValueError):
                tower_guard(*args)
        M = sp.eye(5); M[4, 0] = 1
        with self.assertRaises(ValueError):
            truncate(M, 1)
        with self.assertRaises(ValueError):
            basis(2, 1, 1)


if __name__ == "__main__":
    unittest.main()
