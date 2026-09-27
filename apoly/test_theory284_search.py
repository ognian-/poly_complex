import unittest
from fractions import Fraction

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdapterRegistry
from theory284_search import Driver, counts, gamma_shift_ratio, source_role
from theory275_search_matched import ordered_matching


class SourceRoleTests(unittest.TestCase):
    def setUp(self):
        self.driver = object.__new__(Driver)
        self.driver.overlay = {}
        self.driver.registry = CoherentAdapterRegistry([])
        self.driver._record_cache = {}
        self.role = {"name": "producer", "positive_tokens": ["pole"]}
        self.question = {"id": "q", "receiver": "literal-receiver"}
        self.record = self.driver._overlay_record({"id": "actual", "features": ["pole"], "status": "scoped"})
        self.record.pointer = {"payload_digest": "payload", "source_digest": "source"}
        self.review = {"record_id": "actual", "role": "producer", "question": "q",
            "receiver": "literal-receiver", "payload_digest": "payload", "source_digest": "source",
            "reviewer": "manual fixture reviewer", "source_anchor": "proof:1-4",
            "guards": ["fixture scope"], "classification": "reviewed-partial-producer"}

    def test_guard_only_candidate_rejected(self):
        r = self.driver._overlay_record({"id": "guard", "guards": ["chow coordinate local map not supplied"]})
        q = AtlasSearchQueryV3.from_dict({"name": "guard", "channels": [],
            "required_tokens": ["chow", "coordinate", "local", "map"]})
        result = self.driver._candidate([r], q)
        self.assertFalse(result["admissible"])
        self.assertEqual(result["matched"], [])
        self.assertEqual(result["guard_only_matched"], ["chow", "coordinate", "local", "map"])

    def test_unknown_role_not_producer(self):
        self.assertEqual(source_role(self.record, self.role, self.question)["disposition"], "unreviewed-source-role")

    def test_review_binding_includes_receiver_question_and_source(self):
        for key in ("receiver", "question", "payload_digest", "source_digest", "role"):
            with self.subTest(key=key):
                result = source_role(self.record, self.role, self.question, {**self.review, key: "wrong"})
                self.assertFalse(result["source_role_supported"])

    def test_open_ask_cannot_be_producer(self):
        self.record.status = "open-frontier"
        self.assertEqual(source_role(self.record, self.role, self.question, self.review)["disposition"],
                         "rejected-open-record-as-producer")

    def test_reviewed_partial_is_not_native_binding(self):
        result = source_role(self.record, self.role, self.question, self.review)
        self.assertTrue(result["source_role_supported"])
        self.assertFalse(result["native_binding"])

    def test_ordered_matching_retains_positions_and_distinctness(self):
        self.assertEqual(ordered_matching([["b", "a"], ["b"]]), ["a", "b"])
        self.assertEqual(sum(x is not None for x in ordered_matching([["a"], ["a"]])), 1)

    def test_counts_distinguish_rows_occurrences_ids_and_overlay(self):
        row = lambda ids, overlay=(): {"ids": ids, "admissible": True, "authored_overlay_ids": list(overlay)}
        out = counts({"strict": [row(["a"])], "multi_input": [row(["a", "b"]), row(["b", "a"]), row(["a", "q"], ["q"])]})
        self.assertEqual(out["metadata_admitted_result_rows"], 4)
        self.assertEqual(out["atlas_operand_occurrences"], 5)
        self.assertEqual(out["distinct_admitted_atlas_ids"], 2)
        self.assertEqual(out["ordered_id_tuples"], 3)
        self.assertEqual(out["unordered_id_sets"], 2)
        self.assertEqual(out["authored_overlay_rows"], 1)

    def test_gamma_shift_keeps_denominator_orientation(self):
        self.assertEqual(gamma_shift_ratio(0, -1)["numerator_factors_s_plus"], [[-1, 1]])
        self.assertEqual(gamma_shift_ratio(-1, 0)["denominator_factors_s_plus"], [[-1, 1]])
        self.assertEqual(gamma_shift_ratio(0, 0)["numerator_factors_s_plus"], [])

    def test_nonintegral_shift_abstains(self):
        with self.assertRaises(ValueError):
            gamma_shift_ratio(0, Fraction(-1, 3))

    def test_shift_booleans_and_floats_rejected(self):
        for invalid in (True, 0.0):
            with self.assertRaises(ValueError):
                gamma_shift_ratio(invalid, -1)


if __name__ == "__main__":
    unittest.main()
