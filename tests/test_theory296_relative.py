import unittest

from apoly.theory296_relative import (
    elliptic_certificates, is_rational_tate, orbit, receipt,
    relative_scope, tate_projector_audit,
)


class RelativeGeometryTests(unittest.TestCase):
    def test_literal_elliptic_isogeny_and_independent_schwarzian(self):
        data = elliptic_certificates()
        self.assertEqual(data["literal_degree2_isogeny"]["containment_residual"], 0)
        self.assertEqual(data["quartic_to_cubic"]["containment_residual"], 0)
        self.assertEqual(data["origin_endomorphism"]["degree"], 6)
        self.assertEqual(data["inherited_schwarzian_identity_residual"], 0)
        self.assertNotEqual(data["j_u_derivative_at_origin"], 0)
        self.assertFalse(data["explicit_native_cycle_column_comparison"])

    def test_surface_tate_orbit_is_not_single_character_hodge_type(self):
        hostile = (3, 3, 3, 7)
        self.assertEqual(sum(hostile), 16)
        self.assertFalse(is_rational_tate(hostile))
        self.assertIn((1, 1, 1, 5), orbit(hostile))
        self.assertTrue(is_rational_tate((2, 2, 6, 6)))
        for invalid in ((0, 2, 6, 0), (1, 1, 1, 1), (1.0, 1, 1, 5)):
            with self.assertRaises(ValueError):
                orbit(invalid)

    def test_exhaustive_actual_projector_ranks(self):
        data = tate_projector_audit()
        self.assertEqual(data["native_Tate_receiver_rank"], 6300)
        self.assertEqual(data["surface_rational_Tate_rank"], 175)
        self.assertEqual(data["old_e_containing_projector_rank"], 72)
        self.assertEqual(sum(data[k] for k in ("native_Tate_receiver_rank",
                         "native_nonTate_nonzero_pair_rank",
                         "native_zero_pair_sum_rank_not_adjudicated")), 14707)

    def test_relative_scope_guards(self):
        self.assertEqual(relative_scope(1, True, True, True, True)["global_base_change"],
                         "finite surjective")
        self.assertEqual(relative_scope(2, True, True, True, False)["global_base_change"],
                         "projective generically finite alteration")
        for args in ((1, False, True, True), (1, True, False, True),
                     (1, True, True, False), (2, True, True, True, True)):
            with self.assertRaises(ValueError):
                relative_scope(*args)

    def test_relative_scope_requires_exact_booleans(self):
        for index in range(1, 5):
            for invalid in ("false", "true", "", 0, 1, None, [], {}, object()):
                args = [1, True, True, True, False]
                args[index] = invalid
                with self.subTest(index=index, invalid=invalid):
                    with self.assertRaises(ValueError):
                        relative_scope(*args)
        for invalid in (True, False, -1, "1", 1.0):
            with self.subTest(base_dimension=invalid):
                with self.assertRaises(ValueError):
                    relative_scope(invalid, True, True, True)

    def test_authority_boundaries(self):
        data = receipt()
        self.assertEqual(data["automatic_promotions"], 0)
        self.assertFalse(data["relative_curve"]["algorithm_or_degree_bound"])
        self.assertFalse(data["relative_curve"]["single_effective_cycle_claimed"])
        self.assertFalse(data["relative_curve"]["premises_independently_verified_by_program"])


if __name__ == "__main__":
    unittest.main()
