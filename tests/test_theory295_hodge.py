"""Exact unrestricted surface deformation and pure-sector hostile controls."""
import unittest

import sympy as q

from apoly import theory295_hodge as h


class UnrestrictedHilbertGerm(unittest.TestCase):
    def test_all_normal_directions_and_exact_image(self):
        data = h.unrestricted_normal_deformation()
        self.assertEqual(data["raw_generator_coefficients"], 168)
        self.assertEqual(data["normal_variation_dimension"], 122)
        self.assertEqual(data["hilbert_I_degrees_2_4_8"], [19, 84, 404])
        self.assertEqual(data["hilbert_J_degrees_0_through_18"][8], 282)
        self.assertEqual(data["normal_map_rank"], 122)
        self.assertEqual(data["fixed_ambient_Hilbert_tangent_dimension"], 0)

    def test_nonzero_base_obstruction_and_actual_surviving_direction(self):
        data = h.unrestricted_normal_deformation()
        ds, dt = q.symbols("ds dt")
        self.assertEqual(data["base_obstruction_in_S_mod_J"], (ds+dt)*h.x[3]**4*h.x[4]**4)
        self.assertEqual(data["full_incidence_tangent_dimension"], 1)
        self.assertTrue(data["curved_branch_excluded_for_this_central_support"])
        self.assertFalse(data["all_central_supports_excluded"])

    def test_independent_finite_field_full_matrix(self):
        data = h.independent_normal_rank_mod73()
        self.assertEqual(data["matrix_shape"], [404, 122])
        self.assertEqual(data["rank"], 122)
        self.assertEqual(len(data["pivot_rows"]), 122)


class PureSectorSeparator(unittest.TestCase):
    def test_exact_uniform_annihilator(self):
        data = h.pure_sector_separator()
        self.assertEqual(data["first_possible_nondiagonal_cancellation_degree"], 8)
        self.assertEqual([row["kernel_dimension"] for row in data["annihilator_stages"][:4]], [0, 0, 0, 8])
        self.assertEqual(len(data["degree4_annihilator_basis"]), 8)
        self.assertTrue(data["all_CI_multidegrees_excluded_for_full_class"])
        self.assertFalse(data["projected_CI_classes_excluded"])
        self.assertFalse(data["signed_cycle_sums_excluded"])

    def test_all_four_coefficients_nonzero_for_rational_inputs(self):
        for vector in ((1, 0, 1, -1), (0, 1, 1, 1), (1, 0, 0, 0), (0, 0, 1, 0), (2, -7, q.Rational(1, 3), -2)):
            self.assertEqual(len(q.Poly(h.pure_sector_polynomial(vector), *h.x).terms()), 4)

    def test_invalid_or_zero_rational_input_rejected(self):
        for vector in ((0, 0, 0, 0), (1.0, 0, 0, 0), (q.sqrt(2), 0, 0, 0), (1, 2, 3)):
            with self.assertRaises(ValueError):
                h.pure_sector_polynomial(vector)

    def test_irrational_coefficients_can_cancel_support(self):
        # Why rationality is a real guard: A+iB cancels its p=3 pair.
        polys = h.prior.prior.special_cycles()["projected_determinants_A_B_C_D"]
        hostile = h.prior.prior.coefficient_reduce(polys[0]+h.z*h.z*polys[1])
        self.assertEqual(len(q.Poly(hostile, *h.x).terms()), 2)

    def test_projection_does_not_preserve_unprojected_annihilator(self):
        factors = h.prior.prior.special_cycles()["factor_pairs_A"]
        projected = h.pure_sector_polynomial((1, 0, 0, 0))
        self.assertNotEqual(h.prior.fermat_remainder(factors[0]*projected), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
