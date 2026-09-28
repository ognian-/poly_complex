import unittest

from apoly.theory297_geometry import (
    additional_projectors_audit, cm_isogeny_type, integral_eight_audit,
    integral_eight_multiplier, orbit_phase, principalization_chart_audit, receipt,
)


class Theory297GeometryTests(unittest.TestCase):
    def test_all_raw_ci_characters_and_ambient_cancel(self):
        result = integral_eight_audit()
        self.assertEqual(result["raw_primitive_character_count"], 36)
        self.assertEqual(result["signed_degree"], 0)
        self.assertEqual(sum(row["e_selected"] for row in result["complete_character_check"]), 4)
        for row in result["complete_character_check"]:
            self.assertEqual(row["signed_cycle_multiplier"], 8*row["e_selected"])
        self.assertFalse(result["rational_Chow_equality_claimed"])

    def test_not_a_universal_group_ring_projector(self):
        # This absent CI character survives the eight-term operator; the producer support matters.
        hostile = (1, 1, 4, 1, 7, 2)
        self.assertNotEqual(integral_eight_multiplier(hostile), 0)
        self.assertNotIn(list(hostile), [r["character"] for r in
                                       integral_eight_audit()["complete_character_check"]])

    def test_exact_character_input_guards(self):
        for alpha in ((1., 1, 6, 5, 5, 6), (True, 1, 6, 5, 5, 6),
                      (1, 1, 0, 5, 5, 4), (1, 1, 1, 1, 1, 1)):
            with self.assertRaises(ValueError):
                orbit_phase(alpha, 0)
        with self.assertRaises(ValueError):
            orbit_phase((1, 1, 6, 5, 5, 6), 0, 1)

    def test_zero_pair_rank_and_no_surface_receiver(self):
        result = additional_projectors_audit()
        self.assertEqual(result["zero_pair_projector_rank"], 3871)
        self.assertEqual(result["enlarged_rational_Hodge_algebraicity_receiver_rank"], 10171)
        self.assertEqual(sum(row["rank"] for row in result["strata"].values()), 14707)
        self.assertEqual(sum(row["native_rank"] for row in result["nonTate_surface_orbits"]), 4536)
        self.assertFalse(result["all_classes_Hodge_claimed"])

    def test_complete_local_blowup_chart_principalization(self):
        result = principalization_chart_audit()
        self.assertEqual(result["second_B_equals_h_b_chart"], ["A", "b", "z"])
        self.assertTrue(all("1" in chart for chart in result["last_three_unit_charts"]))
        self.assertEqual([v["count"] for v in result["centres"]], [64, 8, 8, 512])

    def test_distinct_bounded_isogeny_and_native_parameter(self):
        self.assertEqual((cm_isogeny_type(2)["degree"], cm_isogeny_type(2)["k"]), (6, "1"))
        self.assertEqual((cm_isogeny_type(1)["degree"], cm_isogeny_type(1)["k"]), (3, "1/2"))
        self.assertTrue(cm_isogeny_type(1)["squarefree_degree"])
        self.assertFalse(cm_isogeny_type(4)["squarefree_degree"])
        for invalid in (True, 0, -1, 1.0, "1"):
            with self.assertRaises(ValueError):
                cm_isogeny_type(invalid)

    def test_authority_boundaries(self):
        result = receipt()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertTrue(all(not row["native_ABCD_graph_column_calibrated"]
                            for row in result["bounded_isogenies"]))


if __name__ == "__main__":
    unittest.main()
