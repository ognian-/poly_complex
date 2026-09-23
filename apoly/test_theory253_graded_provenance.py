"""Hostile controls for recursive finite-grade route compilation."""
import unittest

from theory253_graded_provenance import RouteEdge, compile_routes


class GradedProvenanceTests(unittest.TestCase):
    def test_ordered_paths_survive_commutative_summary(self):
        edges = [RouteEdge("root", "left", "a", 1),
                 RouteEdge("root", "right", "b", 1),
                 RouteEdge("left", "end", "b", 1),
                 RouteEdge("right", "end", "a", 1)]
        cell = {"id": "square", "boundary_address_routes": [
            ["root->left:a", "left->end:b"],
            ["root->right:b", "right->end:a"]]}
        result = compile_routes("root", edges, target_grade=3, higher_cells=[cell])
        self.assertEqual([x["ordered_tags"] for x in result["terminal_ordered_routes"]],
                         [["a", "b"], ["b", "a"]])
        self.assertEqual(result["commutative_support"],
                         [{"monomial": ["a", "b"], "coefficient": 2}])
        self.assertTrue(result["complete_below_target"])
        self.assertEqual(result["positive_gain_depth_bound"], 2)
        self.assertEqual(result["higher_cells"], [cell])

    def test_zero_grade_cycle_is_not_closed_by_fiat(self):
        result = compile_routes("r", [RouteEdge("r", "s", "x", 0),
                                     RouteEdge("s", "r", "y", 0)],
                                target_grade=3, route_cap=8)
        self.assertFalse(result["complete_below_target"])
        self.assertTrue(result["reachable_zero_grade_cycle"])
        self.assertGreater(result["queue_unexpanded"], 0)
        self.assertIsNone(result["positive_gain_depth_bound"])

    def test_positive_cycle_is_finite_at_target(self):
        result = compile_routes("r", [RouteEdge("r", "r", "loop", 1)],
                                target_grade=4)
        self.assertTrue(result["complete_below_target"])
        self.assertEqual(len(result["truncated_at_grade"]), 1)
        self.assertEqual(result["positive_gain_depth_bound"], 3)

    def test_zero_cycle_beyond_requested_grade_is_not_a_blocker(self):
        result = compile_routes("r", [RouteEdge("r", "z", "jump", 3),
                                      RouteEdge("z", "z", "zero", 0)],
                                target_grade=3)
        self.assertTrue(result["complete_below_target"])
        self.assertEqual(result["reachable_zero_grade_cycle"], [])

    def test_addressed_etp_overlay_retains_two_routes_and_comparison(self):
        # This is the frozen [2,0]/[2,3] prefix shape; the separate ETP
        # receiver test verifies that these are its exact native reductions.
        edges = [RouteEdge("empty", "2", "reduce-2", 1),
                 RouteEdge("2", "20", "reduce-0", 1),
                 RouteEdge("2", "23", "reduce-3", 1)]
        cell = {"id": "etp-fork", "boundary_address_routes": [
            ["empty->2:reduce-2", "2->20:reduce-0"],
            ["empty->2:reduce-2", "2->23:reduce-3"]]}
        result = compile_routes("empty", edges, target_grade=3, higher_cells=[cell])
        self.assertEqual(len(result["terminal_ordered_routes"]), 2)
        self.assertEqual(result["higher_cells"], [cell])
        self.assertTrue(result["complete_below_target"])

    def test_negative_gain_is_rejected(self):
        with self.assertRaises(ValueError):
            compile_routes("r", [RouteEdge("r", "r", "bad", -1)], target_grade=3)
        with self.assertRaises(ValueError):
            compile_routes("r", [RouteEdge("r", "s", "same", 1, "duplicate"),
                                 RouteEdge("r", "t", "same", 1, "duplicate")], target_grade=3)


if __name__ == "__main__":
    unittest.main()
