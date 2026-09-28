import unittest
from itertools import product

from theory310_hodge import (CURVE_CHARS, RECEIVER, UNITS, compile_cycle_recipe,
                            crossing, is_tate, literal_map_audit,
                            native_receiver_audit, orbit,
                            selected_surface_characters, surface_characters)


class Theory310Hodge(unittest.TestCase):
    def test_literal_curve_surface_and_adapter_maps(self):
        r = literal_map_audit()
        self.assertTrue(r["all_polynomial_identities_exact"])
        self.assertEqual(r["constant_H1_rank"], 16)
        self.assertEqual(r["self_traces"], {"h1": 4, "h2": 4, "f+": 8, "f-": 8})

    def test_native_support_and_independent_enumeration(self):
        r = native_receiver_audit()
        self.assertEqual((r["receiver_rank"], r["additional_receiver_rank"]), (336, 304))
        self.assertEqual(r["combined_algebraicity_projector_rank"], 10507)
        self.assertEqual(r["remaining_nonTate_projector_rank"], 4200)
        self.assertTrue(r["independent_native_enumeration_agrees"])
        self.assertEqual(r["type_only_native_rank_not_promoted"], 128)

    def test_surface_counts_reconstructed_from_orbits(self):
        selected = set(selected_surface_characters())
        self.assertEqual(len(surface_characters()), 301)
        self.assertEqual(sum(is_tate(b) for b in surface_characters()), 175)
        self.assertEqual(len(selected), 46)
        for b in selected:
            self.assertFalse(is_tate(b))
            self.assertTrue(set(orbit(b)) <= selected)
            self.assertTrue(crossing(b))
        # New example absent from the old constant j1728 surface orbit.
        self.assertIn((1, 1, 3, 3), selected)

    def test_all_selected_tensor_lines_are_hodge_at_every_embedding(self):
        for beta, left, right in product(selected_surface_characters(), CURVE_CHARS, CURVE_CHARS):
            if (left[2]+beta[0]) % 8 or (right[2]+beta[1]) % 8:
                continue
            for u in UNITS:
                # H1 curve types are determined by actual constant quotient
                # holomorphic forms; the surface has Fermat residue types.
                p_left = 2-sum(u*a % 8 for a in left)//8
                p_right = 2-sum(u*a % 8 for a in right)//8
                p_surface = 3-sum(u*a % 8 for a in beta)//8
                self.assertEqual(p_left+p_right+p_surface, 2)

    def test_recipe_constructs_only_a_named_native_sector(self):
        r = compile_cycle_recipe((1, 1, 3, 3), "h1", "h2")
        self.assertEqual(r["basis_graph_powers"], [0, 1, 2, 3])
        self.assertFalse(r["is_expanded_native_cycle_equation"])
        r = compile_cycle_recipe((2, 2, 2, 2), "f+", "f-")
        self.assertTrue(r["elliptic_adapters"]["left_push_rho"])
        self.assertEqual(r["basis_graph_powers"], [0, 1])

    def test_hostiles_do_not_promote_type_rank_or_change_receiver(self):
        bad = [
            ((1, 2, 1, 4), "h1", "h2", {}),  # pure type, missing producer
            ((1, 1, 3, 3), "f+", "h2", {}),  # absent elliptic deck character
            ((1, 1, 3, 3), "h1", "h2", {"coefficient": "Z"}),
            ((1, 1, 3, 3), "h1", "h2", {"receiver": "Prym-boundary"}),
            ((True, 1, 3, 3), "h1", "h2", {}),
            ((1.0, 1, 3, 3), "h1", "h2", {}),
            ((1, 1, 3, 4), "h1", "h2", {}),
            ((4, 4, 4, 4), "h1", "h2", {}),  # Tate, not this producer scope
        ]
        for beta, left, right, kwargs in bad:
            with self.subTest(beta=beta, left=left, kwargs=kwargs):
                with self.assertRaises(ValueError):
                    compile_cycle_recipe(beta, left, right, **kwargs)


if __name__ == "__main__":
    unittest.main()
