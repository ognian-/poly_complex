#!/usr/bin/env python3
import unittest

from theory167_counterfactual_search import SearchState, compute, checks, step


class CounterfactualSearchTests(unittest.TestCase):
    def test_pure_repeat(self):
        state = SearchState("occurrence")
        one = step(state, "observe:hodge")
        self.assertEqual(one, step(state, "observe:hodge"))
        self.assertEqual(state.observations, ())

    def test_clock_free_and_holdout(self):
        panel = compute()
        self.assertTrue(all(checks(panel).values()))
        self.assertFalse(panel["holdout"]["recovered"])
        self.assertEqual(panel["holdout"]["shortest_cost"], 11)
        self.assertTrue(panel["all_transitions_serialized"])
        self.assertEqual(panel["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
