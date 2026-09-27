import unittest

from theory289_hodge import (actual_pair_matrix, character_checks,
                             chart_euler_checks, filtration_dimensions,
                             hidden_pole_hostile, restricted_lattice,
                             sector_census)


class Theory289HodgeTest(unittest.TestCase):
    def test_opposite_global_residue_character(self):
        self.assertEqual(character_checks()["rho_q_eigenvalues"], ["i", "-i"])

    def test_differential_cannot_be_dropped(self):
        self.assertTrue(character_checks()["numerator_only_character_rejected"])

    def test_projective_degree_and_opposite_scaling(self):
        rows = chart_euler_checks()["modes"]
        self.assertEqual([r["projective_degree"] for r in rows], [10, 10])
        self.assertEqual([r["R_exponent"] for r in rows], [-2, 2])

    def test_both_exact_euler_coefficients(self):
        rows = chart_euler_checks()["modes"]
        self.assertEqual([r["Euler_reduction"] for r in rows], ["-3/4", "-5/4"])

    def test_old_complex_kernel_is_detected(self):
        data = actual_pair_matrix()
        self.assertEqual(data["complex_kernel_dimension"], 0)
        self.assertEqual(data["opposite_row_value_on_old_kernel"], "-2*i*p_minus")

    def test_full_sector_not_replaced_by_actual_plane(self):
        data = sector_census()
        self.assertEqual(data["rank"], 24)
        self.assertEqual(data["hodge_dimensions"], {"(1, 3)": 6, "(2, 2)": 12, "(3, 1)": 6})

    def test_f1_membership_has_degree_obstruction(self):
        self.assertTrue(sector_census()["no_40_degree_test"])

    def test_actual_filtered_annihilator_is_not_hodge(self):
        data = filtration_dimensions()
        self.assertEqual(data["annihilator_F_dimensions"], {1: 22, 2: 16, 3: 4, 4: 0})
        self.assertTrue(data["not_Hodge_subvariation"])

    def test_unit_determinant_does_not_make_lattice_regular(self):
        data = restricted_lattice()
        self.assertEqual(data["relative_orders"], [-2, 2])
        self.assertEqual(data["determinant_order"], 0)
        self.assertEqual(data["two_defect_lengths"], [2, 2])

    def test_restricted_connection_residues(self):
        data = restricted_lattice()
        self.assertEqual(data["quotient_connection_residues"], [-2, 2])
        self.assertEqual(data["normalized_quotient_residues"], [0, 0])

    def test_full_extension_kernel_pole_hostile(self):
        data = hidden_pole_hostile()
        self.assertTrue(data["restricted_normalization_regular"])
        self.assertFalse(data["full_normalization_regular"])
        self.assertEqual(data["remaining_kernel_pole_order"], 3)


if __name__ == "__main__":
    unittest.main()
