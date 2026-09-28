import unittest
from fractions import Fraction
from itertools import product

import sympy as s

from apoly.theory298_geometry import plane_pham_pairing
from apoly.theory299_hodge import (
    curve_map_audit, integral_gluing_audit, marked_pairing,
    native_receiver_audit, plane_gluing_coefficients, plane_gluing_pairing, receipt,
)


class Theory299HodgeTests(unittest.TestCase):
    def test_literal_maps_and_actual_joint_character_span(self):
        row = curve_map_audit()
        self.assertEqual(row["new_differential_determinant"], 2)
        self.assertEqual(row["joint_H1_rank"], 8)
        self.assertFalse(row["new_maps_are_individual_Fermat_character_lines"])
        self.assertEqual(row["new_pair_swap_H1_eigenvalues"], [-1, 1])

    def test_native_rank_and_rational_orbits(self):
        row = native_receiver_audit()
        self.assertEqual(row["receiver_rank"], 32)
        self.assertEqual(row["additional_rank"], 24)
        self.assertEqual(row["new_combined_algebraicity_projector_rank"], 10203)
        self.assertEqual(row["remaining_nonTate_projector_rank"], 4504)
        self.assertEqual(row["rational_character_orbit_sizes"], [2]*4+[4]*6)
        self.assertFalse(row["remaining_rank_is_rational_Hodge_dimension"])

    def test_explicit_plane_sums_match_inherited_absolute_pairing(self):
        for which in ("even", "odd"):
            coefficients = plane_gluing_coefficients(which)
            # 512 representatives cover all possible plane-period shifts.
            for p, q, c in product(range(8), repeat=3):
                deck = (p, 0, c, q, 0)
                literal = sum(n*plane_pham_pairing(label, deck)
                              for label, n in coefficients.items())
                self.assertEqual(literal, plane_gluing_pairing(which, deck))

    def test_gluing_is_real_not_individual_integrality(self):
        self.assertEqual(marked_pairing((4, 4, 0, 0), (0, 0, 0, 0, 0)), Fraction(1, 2))
        self.assertEqual(Fraction(plane_gluing_pairing("even", (0, 0, 0, 0, 0)), 2), Fraction(-1, 2))
        self.assertEqual(marked_pairing((0, 0, 4, 4), (1, 0, 0, 0, 0)), Fraction(-1, 2))

    def test_all_decks_and_full_lattice_guard(self):
        row = integral_gluing_audit()
        self.assertEqual(row["exhaustive_combined_integral_pairing_tests"], 65536)
        self.assertEqual(row["gluing_group_invariants"], [2, 2])
        self.assertEqual(row["primitive_union_determinant_log2"], 1663)
        self.assertEqual(row["full_union_with_h2_determinant_log2"], 1660)
        self.assertFalse(row["orthogonal_sum_already_saturated"])
        self.assertFalse(row["glued_integral_classes_have_integral_cycle_representatives_proved"])

    def test_hostile_single_half_coordinate_cannot_glue(self):
        # These two deck exponents have IDENTICAL all-plane pairings;
        # their marked periods differ by 1/2, so no plane correction helps.
        first, second = (0, 0, 0, 0, 0), (1, 1, 0, 0, 0)
        self.assertEqual(plane_gluing_pairing("even", first), plane_gluing_pairing("even", second))
        self.assertEqual(marked_pairing((4, 0, 0, 0), first)
                         -marked_pairing((4, 0, 0, 0), second), Fraction(1, 2))

    def test_exact_input_boundaries(self):
        for value in (True, 0.5, 1j, s.sqrt(2)):
            with self.assertRaises(ValueError):
                marked_pairing((value, 0, 0, 0), (0, 0, 0, 0, 0))
        for deck in ((True, 0, 0, 0, 0), (0, 0), [0]*5):
            with self.assertRaises(ValueError):
                plane_gluing_pairing("even", deck)
        with self.assertRaises(ValueError):
            plane_gluing_coefficients("all")

    def test_receipt_is_json_serializable(self):
        import json
        self.assertEqual(json.loads(json.dumps(receipt()))["schema"], "Theory299Hodge-v1")


if __name__ == "__main__":
    unittest.main()
