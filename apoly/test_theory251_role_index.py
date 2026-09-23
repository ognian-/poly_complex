#!/usr/bin/env python3
"""Relational recall and honest selection losses for reviewed techniques."""
import unittest

from mechanism_role_index import MechanismRoleIndex
from theory250_library import library


class RoleIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = MechanismRoleIndex(library())

    def state(self):
        return {"id": "unlabelled-fold-question", "question": "what did this quotient lose?",
                "objects": {"x": {"sort": "OccurrenceComplex", "category": "carrier"},
                            "y": {"sort": "QuotientComplex", "category": "carrier"}},
                "relations": [["folds_to", "x", "y"]], "guards": {},
                "events": [], "branches": [], "budgets": {}}

    def test_structural_retrieval_without_lineage_words(self):
        row = self.index.retrieve(self.state())
        self.assertIn("fold.chain-fibre-retention.v1", row["contract_ids"])
        selected = next(x for x in row["selected"]
                        if x["id"] == "fold.chain-fibre-retention.v1")
        self.assertIn("relational-role", selected["channels"])
        self.assertEqual(row["authority"],
                         "source-reviewed pointers only; exact matcher and receiver-local probe follow")

    def test_wrong_sort_cannot_be_rescued_by_lexical_hint(self):
        s = self.state()
        s["objects"] = {"x": {"sort": "Wrong", "category": "other"},
                        "y": {"sort": "Wrong", "category": "other"}}
        row = self.index.retrieve(s, lexical_ids={"fold.chain-fibre-retention.v1"})
        self.assertNotIn("fold.chain-fibre-retention.v1", row["contract_ids"])
        self.assertGreaterEqual(row["funnel"]["losses"]["missing_typed_roles"], 1)

    def test_selection_is_deterministic_and_logs_cap(self):
        a = self.index.retrieve(self.state(), limit=1)
        b = self.index.retrieve(self.state(), limit=1)
        self.assertEqual(a, b)
        self.assertEqual(len(a["selected"]), 1)
        self.assertEqual(a["funnel"]["losses"]["selection_cap"],
                         a["funnel"]["typed_candidates"] - 1)


if __name__ == "__main__":
    unittest.main()
