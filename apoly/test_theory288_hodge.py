import unittest

from theory288_hodge import (actual_pair_linear_checks, chart_and_residue_checks,
                             fermat_sector, global_action_checks)


class Theory288HodgeTest(unittest.TestCase):
    def test_literal_global_group_and_residue_character(self):
        self.assertEqual(global_action_checks()["order"], 512)

    def test_symmetry_alone_is_not_tate(self):
        data = fermat_sector()
        self.assertEqual(data["rank"], 24)
        self.assertEqual(data["hodge_dimensions"]["(3, 1)"], 6)

    def test_weighted_chart_and_euler_reduction(self):
        data = chart_and_residue_checks()
        self.assertEqual(data["R_scaling_exponent"], -2)
        self.assertEqual(data["double_to_simple_residue_coefficient"], "-3/4")

    def test_actual_pair_real_not_complex_kernel(self):
        data = actual_pair_linear_checks()
        self.assertEqual(data["real_kernel_dimension"], 0)
        self.assertEqual(data["complex_kernel_dimension"], 1)


if __name__ == "__main__":
    unittest.main()
