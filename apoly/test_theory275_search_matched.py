import unittest

from theory275_search_matched import MatchedRoleContentDriver, ordered_matching
import test_theory275_search as prior


class MatchingTests(prior.RoleContentTests):
    def fixture(self):
        driver, records, query = super().fixture()
        driver.__class__ = MatchedRoleContentDriver
        return driver, records, query

    def test_greedy_trap_has_ordered_full_matching(self):
        self.assertEqual(ordered_matching([["a", "b"], ["a"]]), ["b", "a"])

    def test_infeasible_roles_do_not_invent_ingredient(self):
        out = ordered_matching([["a"], ["a"]])
        self.assertEqual(sum(x is not None for x in out), 1)
        self.assertIn(None, out)

    def test_directional_matching_retains_role_indices(self):
        self.assertEqual(ordered_matching([["b"], ["a", "b"]]), ["b", "a"])
        self.assertEqual(ordered_matching([["a", "b"], ["b"]]), ["a", "b"])


if __name__ == "__main__":
    unittest.main()
