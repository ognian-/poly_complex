import unittest
from itertools import product

import sympy as sp

from theory314_hodge import (
    MAP_KIND, RECEIVER, branch_audit, branch_data, cup_and_deck_audit,
    degree_two_locus_audit, native_recipe, receive_packet, universal_map_audit,
)


class DegreeTwoNonTateLocus(unittest.TestCase):
    def test_actual_map_identity_kernel_and_differential(self):
        out = universal_map_audit()
        self.assertTrue(out["all_exact_residuals_zero"])
        self.assertFalse(out["modular_arithmetic_used"])
        self.assertEqual(out["differential"], "dz/Y=dX/y")

    def test_both_new_loci_and_smoothness(self):
        for branch in (1, -1):
            out = branch_audit(branch)
            self.assertTrue(out["new_parameter_square_not_minus49over8"])
            self.assertTrue(out["smooth_and_nondegenerate"])
            self.assertEqual(out["map_degree"], 2)
            self.assertEqual(out["source_j"], 287496)
            self.assertEqual(out["composite_curve_degree"], 32)
        self.assertNotEqual(branch_data(1)["parameter_square"], branch_data(-1)["parameter_square"])

    def test_complete_degree_two_scope_is_not_all_degree_scope(self):
        out = degree_two_locus_audit()
        self.assertTrue(out["not_a_classification_of_all_isogenies_or_rational_Hodge_loci"])
        self.assertEqual(out["new_u_polynomial"], "3969*u^2+1026*u-4991")
        self.assertIn("old base locus", out["zero_kernel_root_branch"])

    def test_wrong_kernel_and_wrong_scale_fail_exactly(self):
        b = branch_data(1)
        e, u, A, B = (b[k] for k in ("e", "u", "A", "B"))
        self.assertNotEqual(sp.simplify((e+1)**2+8*(e+1)+8*(1+u)), 0)
        X, y = sp.symbols("X y")
        z = X+A+B/X
        wrong_Y = y*(1+B/X**2)
        residual = sp.together(wrong_Y**2-z*(z*z-2*A*z+A*A-4*B))
        numerator = sp.fraction(residual)[0]
        self.assertNotEqual(sp.rem(numerator, y*y-X*(X*X+A*X+B), y), 0)
        self.assertNotEqual(sp.simplify(8*A*A-9*B), 0)

    def test_full_K_channel_dependence_and_degree64_normalization(self):
        out = cup_and_deck_audit()
        self.assertEqual(out["channel_trace_matrix"], [[32, 0], [0, 32]])
        self.assertEqual(out["K_projector_rank"], 8)
        self.assertEqual(out["source_cycle_gram"], [[1048576, 0], [0, 1048576]])
        self.assertEqual(out["native_cycle_gram"], [[16384, 0], [0, 16384]])
        self.assertEqual(out["eight_channel_translates_rank"], 2)
        self.assertEqual(out["native_cup_dual_multiplier"], "1/16384")

    def test_all_four_parameter_pairs_and_channels(self):
        for left, right, lc, rc in product((1, -1), (1, -1), ("plus", "minus"), ("plus", "minus")):
            out = native_recipe(left_branch=left, right_branch=right, left_channel=lc, right_channel=rc)
            self.assertEqual(out["actual_special_cycle_rank"], 2)
            self.assertEqual(out["new_uniform_rank"], 0)
            self.assertEqual(out["unchanged_uniform_complement_rank"], 4072)

    def test_strict_branches_and_degrees(self):
        for kwargs in (
            {"left_branch": True}, {"right_branch": 1.0}, {"left_branch": "1"},
            {"right_branch": 0}, {"left_branch": 2},
            {"isogeny_degree": True}, {"isogeny_degree": 2.0}, {"isogeny_degree": 1},
            {"native_degree": True}, {"native_degree": 64.0}, {"native_degree": 32},
            {"native_degree": 8}, {"native_degree": 256},
        ):
            with self.assertRaises(ValueError):
                native_recipe(**kwargs)

    def test_receiver_map_coefficient_and_character_hostiles(self):
        for kwargs in (
            {"coefficient": "Z"}, {"receiver": "all-4072"},
            {"map_kind": "same-j-287496"}, {"map_kind": "unspecified-isogeny"},
            {"left_channel": "fixed"}, {"right_channel": "deck-stable-plus"},
            {"beta": [4, 4, 4, 4]}, {"beta": [2, 2, 1, 3]},
            {"beta": [True, 2, 2, 2]}, {"beta": [2.0, 2, 2, 2]},
        ):
            with self.assertRaises(ValueError):
                native_recipe(**kwargs)

    def test_interface_packet_exact_fields_and_nested_types(self):
        packet = {"coefficient": "Q", "receiver": RECEIVER, "beta": [2, 2, 2, 2],
                  "left_branch": 1, "right_branch": -1,
                  "left_channel": "plus", "right_channel": "minus",
                  "map_kind": MAP_KIND, "isogeny_degree": 2, "native_degree": 64}
        self.assertEqual(receive_packet(packet)["branches"], [1, -1])
        for hostile in ({**packet, "new_uniform_rank": 2},
                        {k: v for k, v in packet.items() if k != "map_kind"},
                        {**packet, "left_branch": True},
                        {**packet, "beta": [2, 2, 2, False]}):
            with self.assertRaises(ValueError):
                receive_packet(hostile)


if __name__ == "__main__":
    unittest.main()
