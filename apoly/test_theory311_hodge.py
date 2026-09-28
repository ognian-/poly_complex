import unittest

import theory311_hodge as h


class Theory311HodgeTests(unittest.TestCase):
    def test_literal_maps(self):
        r = h.literal_map_audit()
        self.assertTrue(r["all_literal_polynomial_checks_pass"])
        self.assertEqual(r["omitted_J_hostile_K_exponents"], [6, 2, 6, 2])
        self.assertFalse(r["separate_pi_plus_is_deck_stable"])

    def test_native_span_and_inherited_ranks(self):
        r = h.native_receiver_audit()
        self.assertEqual((r["actual_generator_count"], r["combined_constant_receiver_rank"],
                          r["combined_algebraicity_projector_rank"], r["remaining_projector_rank"]),
                         (128, 464, 10635, 4072))
        self.assertTrue(r["inherited_old32_contained_in_336"])

    def test_all_four_orbits_and_channel_recipes(self):
        for beta in h.new_surface_characters():
            for left in h.valid_channels(beta[0]):
                for right in h.valid_channels(beta[1]):
                    r = h.compile_cycle_recipe(beta, left, right)
                    self.assertEqual(len(r["surface_orbit"]), 4)
                    self.assertEqual(r["automatic_promotions"], 0)

    def test_wrong_support_not_promoted(self):
        for beta in ((2, 2, 2, 2), (1, 1, 3, 3), (3, 3, 3, 7)):
            with self.assertRaises(ValueError):
                h.compile_cycle_recipe(beta, "h1", "h1")

    def test_wrong_deck_channel_rejected(self):
        with self.assertRaises(ValueError):
            h.compile_cycle_recipe((1, 2, 1, 4), "f+", "h1")
        with self.assertRaises(ValueError):
            h.compile_cycle_recipe((2, 1, 1, 4), "h1", "f-")

    def test_literal_input_guards(self):
        for beta in ((True, 2, 1, 4), (1.0, 2, 1, 4), (1, 2, 1, 12), (1, 2, 1)):
            with self.assertRaises(ValueError):
                h.compile_cycle_recipe(beta, "h1", "h1")
        for kwargs in ({"coefficient": "Z"}, {"receiver": "other"}):
            with self.assertRaises(ValueError):
                h.compile_cycle_recipe((1, 2, 1, 4), "h1", "h1", **kwargs)

    def test_varying_not_uniform(self):
        r = h.varying_factor_audit()
        self.assertEqual(r["rational_Hodge_rank_outside_isogeny_loci"], 0)
        self.assertEqual(r["rational_Hodge_rank_on_Js_isogenous_Ei"], 2)
        self.assertFalse(r["special_directions_included_in_uniform10635"])


if __name__ == "__main__":
    unittest.main()
