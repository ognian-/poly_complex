import unittest
from fractions import Fraction
from itertools import product

from theory313_hodge import (
    RECEIVER, SURFACE_ORBIT, cup_and_deck_audit, literal_map_audit,
    native_recipe, strict_character, surface_audit,
)


class SpecialNonTatePilot(unittest.TestCase):
    def test_literal_maps_and_distinct_degrees(self):
        out = literal_map_audit()
        self.assertTrue(out["literal_containment_and_adapters"])
        self.assertEqual(out["Fermat_curve_to_Ei_degree"], 16)
        self.assertEqual(out["Fermat_product_degree"], 256)
        self.assertEqual(out["resolved_surface_map_degree"], 8)
        self.assertNotEqual(out["wrong_root_branch_j"], 1728)

    def test_smallest_actual_non_tate_orbit(self):
        out = surface_audit()
        self.assertEqual(out["minimal_nonTate_orbit_size"], 2)
        self.assertEqual(out["surface_hodge_types"], [[2, 0], [0, 2]])
        self.assertEqual(out["exceptional_pair_sums"], [4, 4])

    def test_full_K_projector_and_native_normalization(self):
        out = cup_and_deck_audit()
        self.assertEqual(out["K_projector_rank"], 8)
        self.assertEqual(out["native_cycle_gram"], [[4096, 0], [0, 4096]])
        self.assertEqual(out["native_cup_dual_multiplier"], "1/4096")
        self.assertEqual(out["source_cycle_gram"], [[262144, 0], [0, 262144]])
        # Four channel pairs and two translates are not eight new directions.
        self.assertEqual(out["eight_channel_translates_rank"], 2)

    def test_every_labelled_channel_has_a_recipe_not_extra_rank(self):
        for beta, left, right in product(SURFACE_ORBIT, ("plus", "minus"), ("plus", "minus")):
            out = native_recipe(beta, left_channel=left, right_channel=right)
            self.assertEqual(out["actual_special_cycle_rank"], 2)
            self.assertEqual(out["new_uniform_rank"], 0)
            self.assertEqual(out["unchanged_uniform_complement_rank"], 4072)

    def test_wrong_parameter_branch_and_equal_j_rejected(self):
        for kwargs in (
            {"left_u": Fraction(-7, 9)}, {"right_u": Fraction(-7, 9)},
            {"left_u": 7/9}, {"right_u": True}, {"left_u": 0},
            {"map_kind": "same-j-1728"}, {"map_kind": "unspecified-isogeny"},
        ):
            with self.assertRaises(ValueError):
                native_recipe(**kwargs)

    def test_receiver_coefficient_and_normalization_guards(self):
        for kwargs in (
            {"coefficient": "Z"}, {"receiver": "all-4072"},
            {"left_channel": "fixed-Ei"}, {"right_channel": "deck-stable-plus"},
            {"native_degree": 8}, {"native_degree": 16}, {"native_degree": 256},
            {"native_degree": 64.0}, {"native_degree": True},
        ):
            with self.assertRaises(ValueError):
                native_recipe(**kwargs)
        self.assertEqual(native_recipe()["receiver"], RECEIVER)

    def test_unsupported_Tate_and_other_nonTate_targets_rejected(self):
        for beta in ((2, 6, 1, 7), (2, 2, 1, 3), (4, 4, 4, 4)):
            with self.assertRaises(ValueError):
                native_recipe(beta)
        for beta in ((True, 2, 2, 2), (2., 2, 2, 2), (0, 2, 2, 4), (2, 2, 2), (2, 2, 2, 3)):
            with self.assertRaises(ValueError):
                strict_character(beta)


if __name__ == "__main__":
    unittest.main()
