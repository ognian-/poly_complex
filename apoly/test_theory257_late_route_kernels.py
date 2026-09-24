"""Hostile tests of route-role predicates; no mathematical promotion tests."""
import ast
from copy import deepcopy
import unittest

from theory257_adjudication import selected
from theory257_late_route_kernels import LateRouteKernels, build, route_projections
from theory257_merge import review_complete


class LateRouteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = build()
        cls.records = {r["record_id"]: r for r in cls.packet["records"]}
        cls.rows = {r["record_id"]: r for r in selected() if r["record_id"] in cls.records}

    def test_exact_allocation_complete_not_proof(self):
        self.assertEqual(self.packet["allocated"], 1132)
        self.assertEqual(self.packet["reviewed"], 1132)
        self.assertEqual(self.packet["unresolved"], [])
        self.assertTrue(all(self.packet["source_unchanged"].values()))
        for row in self.records.values():
            self.assertTrue(review_complete(row, "late-route-review-v1.json"))
            self.assertFalse(row["mathematical_claim_verified"])
            self.assertEqual(row["automatic_promotions"], 0)

    def test_altered_selected_payload_refused(self):
        source = deepcopy(self.rows["T156-RULE-R007"])
        source["payload"]["authority"] = "proved"
        engine = LateRouteKernels(record_ids=self.rows)
        with self.assertRaisesRegex(ValueError, "payload/source mismatch"):
            engine.adjudicate(source)

    def test_changed_native_guard_does_not_match(self):
        source = self.rows["T156-RULE-R007"]
        engine = LateRouteKernels(record_ids=self.rows)
        _, index = engine.prepare(156)
        for item in index[source["record_id"]]:
            item["payload"]["guard"] = "invented guard discharge"
        with self.assertRaisesRegex(ValueError, "no complete native route"):
            engine.adjudicate(source)

    def test_formal_address_keeps_actual_statement(self):
        records = [r for r in self.records.values() if r["retained_claim"]["native_role"] == "Lean shadow"]
        self.assertEqual(len(records), 66)
        self.assertTrue(all("formal_source_statement" in r["retained_claim"] for r in records))
        self.assertTrue(any("rfl" in r["retained_claim"]["formal_source_statement"] for r in records))

    def test_aggregate_hostile_is_not_individual_witness(self):
        rows = [r for r in self.records.values() if r["record_id"].startswith(("T154-HOSTILE", "T155-HOSTILE"))]
        self.assertEqual(len(rows), 10)
        self.assertTrue(all("aggregate phase-count control slot" in r["retained_claim"]["scope"] for r in rows))

    def test_open_obligations_can_be_complete_reviews(self):
        rows = [r for r in self.records.values() if r["retained_claim"]["native_role"] in {"open", "open frontier", "open-horn"}]
        self.assertTrue(rows)
        self.assertTrue(all("does not discharge" in r["retained_claim"]["scope"] for r in rows))

    def test_unreviewed_runtime_call_has_no_wildcard(self):
        tree = ast.parse("def additions():\n for row in dangerous_runtime():\n  routes.append(row)\n")
        output, errors = route_projections(tree, {})
        self.assertEqual(output, [])
        self.assertTrue(errors)


if __name__ == "__main__":
    unittest.main()
