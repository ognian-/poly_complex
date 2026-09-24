"""Sampling controls: quotas and exclusions are independent of mathematical yield."""
from copy import deepcopy
import unittest
from theory258_bulk_selection import choose


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.rows = [{"collection": "nodes", "record_id": f"n{i}", "stratum": "old"}
                     for i in range(10)]
        self.quotas = [{"collection": "nodes", "era": "old", "population": 10, "selected": 3}]
        self.excluded = {("nodes", "n0"), ("nodes", "n1"), ("nodes", "n2")}

    def test_deterministic_disjoint_quota(self):
        selected, receipt = choose(self.rows, self.quotas, self.excluded)
        reverse, reverse_receipt = choose(list(reversed(self.rows)), self.quotas, self.excluded)
        self.assertEqual((selected, receipt), (reverse, reverse_receipt))
        self.assertEqual(len(selected), 3)
        self.assertFalse({(r["collection"], r["record_id"]) for r in selected} & self.excluded)
        self.assertEqual(receipt[0]["conditional_inclusion_fraction"], [3, 7])

    def test_duplicate_ids_missing_exclusions_and_capacity_reject(self):
        for rows, quotas, excluded in (
                (self.rows + [self.rows[0]], self.quotas, self.excluded),
                (self.rows, self.quotas, self.excluded | {("nodes", "absent")}),
                (self.rows, [{**self.quotas[0], "selected": 8}], self.excluded)):
            with self.assertRaises(ValueError):
                choose(rows, quotas, excluded)

    def test_hint_or_prospective_claim_cannot_change_selection(self):
        mutated = deepcopy(self.rows)
        for row in mutated:
            row["assistant_family_hint"] = "unknown or difficult"
            row["prospective_authority"] = "never inspected"
        left = choose(self.rows, self.quotas, self.excluded)[0]
        right = choose(mutated, self.quotas, self.excluded)[0]
        self.assertEqual([r["record_id"] for r in left], [r["record_id"] for r in right])


if __name__ == "__main__":
    unittest.main()
