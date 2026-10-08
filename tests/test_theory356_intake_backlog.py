"""Coverage, physical provenance and authority attacks on the original-slot join."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

import theory356_intake_backlog as backlog


class OriginalSlotBacklog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest, cls.receipts, cls.slots = backlog.load_export()
        cls.by_receipt = {r["receipt_id"]: r for r in cls.receipts}
        cls.source_slot = next(s for s in cls.slots if s["paper_id"] == "2609.38002"
                               and s["slot_kind"] == "proof_map")
        cls.source_receipt = cls.by_receipt[cls.source_slot["receipt_id"]]
        cls.source_reading = backlog.physical_row(cls.source_receipt["canonical_reading"])

    def test_whole_requested_denominator_and_adoptions(self):
        # The October reuse receipts must remain visible, without becoming new evidence.
        counts = backlog.count_rows(self.receipts, self.slots)
        for key, expected in backlog.EXPECTED.items():
            self.assertEqual(counts[key], expected)
        adopted = [r for r in self.receipts if r["adopted_october_receipt"]]
        self.assertEqual(len(adopted), 279)
        self.assertEqual(sum(r["adopted_from_inherited_ik"] for r in adopted), 9)
        self.assertTrue(all(r["same_source_not_independent_evidence"] for r in adopted))
        self.assertEqual(len({s["slot_id"] for s in self.slots}), 22135)
        self.assertEqual(self.manifest["completion"], backlog.COMPLETION)
        self.assertFalse(self.manifest["completion"]["manual_semantic_mapping_complete"])

    def test_adopted_same_paper_slots_have_distinct_library_identity(self):
        paper = next(r["paper_id"] for r in self.receipts
                     if r["adopted_october_receipt"] and not r["adopted_from_inherited_ik"])
        rows = [s for s in self.slots if s["paper_id"] == paper and
                s["slot_kind"] == "main_results" and s["zero_based_slot_index"] == 0]
        self.assertEqual(len(rows), 2)
        self.assertNotEqual(rows[0]["slot_id"], rows[1]["slot_id"])
        self.assertNotEqual(rows[0]["receipt_id"], rows[1]["receipt_id"])

    def test_original_proof_payload_and_source_limits_survive(self):
        slot, receipt, reading = self.source_slot, self.source_receipt, self.source_reading
        backlog.verify_slot(slot, receipt, reading)
        self.assertEqual(slot["original_payload"], reading["proof_map"][0])
        self.assertEqual(receipt["original_reading_context"]["unread_parts"], reading["unread_parts"])
        self.assertEqual(receipt["original_reading_context"]["limitations"], reading["limitations"])
        self.assertEqual(receipt["original_reading_context"]["reading_depth"], "incomplete")
        self.assertEqual(receipt["mechanism_refs"], [])
        self.assertFalse(slot["fresh_source_reading_claimed"])
        self.assertEqual(slot["semantic_mapping_status"], "manual-mapping-pending")

    def test_zero_card_failure_and_unread_diagrams_keep_original_context(self):
        for paper in ("2609.21524v1", "2609.24779v1"):
            receipt = next(r for r in self.receipts if r["paper_id"] == paper)
            reading = backlog.physical_row(receipt["canonical_reading"])
            self.assertEqual(receipt["mechanism_refs"], [])
            for key in backlog.RETAINED:
                self.assertEqual(receipt["original_reading_context"][key], reading[key])
            slots = [s for s in self.slots if s["receipt_id"] == receipt["receipt_id"]]
            self.assertEqual(len(slots), len(reading["main_results"]) + len(reading["proof_map"]))
            for slot in slots:
                backlog.verify_slot(slot, receipt, reading)

    def test_hostile_indices_digests_mapping_and_promotions_reject(self):
        attacks = (("zero_based_slot_index", -1), ("zero_based_slot_index", True),
                   ("zero_based_slot_index", 10**6), ("reading_sha256", "0"*64),
                   ("payload_sha256", "0"*64), ("slot_id", "T356S-"+"0"*64),
                   ("automatic_promotions", True), ("automatic_promotions", 1),
                   ("composable", True), ("fresh_source_reading_claimed", True),
                   ("semantic_mapping_status", "reviewed"),
                   ("receiver_local_adjudication_status", "proved"))
        for key, value in attacks:
            with self.subTest(key=key, value=value):
                mutated = deepcopy(self.source_slot)
                mutated[key] = value
                with self.assertRaises(ValueError):
                    backlog.verify_slot(mutated, self.source_receipt, self.source_reading)
        mutated = deepcopy(self.source_slot)
        mutated["original_payload"]["mechanism"] += " forged conclusion"
        with self.assertRaises(ValueError):
            backlog.verify_slot(mutated, self.source_receipt, self.source_reading)

    def test_physical_pin_hostiles_reject(self):
        for key, value in (("sha256", "0"*64), ("record_sha256", "0"*64),
                           ("line", True), ("line", 0), ("line", 10**8)):
            with self.subTest(key=key):
                mutated = deepcopy(self.source_receipt["canonical_reading"])
                mutated[key] = value
                with self.assertRaises(ValueError):
                    backlog.physical_row(mutated)

    def test_member_pin_is_distinct_from_containing_archive_and_checks_exact_member(self):
        receipt = next(r for r in self.receipts if r["paper_id"] == "2609.22576v1")
        reference = backlog.source_pin(receipt["source_files"][0])
        self.assertEqual(reference["reader_encoding"], "tar-member")
        self.assertNotEqual(reference["sha256"], reference["raw_sha256"])
        backlog.verify_source_pin(reference)
        for key, value in (("sha256", "0"*64), ("raw_sha256", "0"*64),
                           ("archive_member", "../unsafe.tex")):
            with self.subTest(key=key):
                mutated = deepcopy(reference)
                mutated[key] = value
                with self.assertRaises(ValueError):
                    backlog.verify_source_pin(mutated)

    def test_query_returns_retained_questions_and_actual_original_guard(self):
        first = backlog.query("filtration", paper_id="2609.38002", limit=2)
        second = backlog.query("filtration", paper_id="2609.38002", limit=2)
        self.assertEqual(first, second)
        self.assertEqual(first["matching_slot_references"], 2)
        self.assertEqual({r["slot_kind"] for r in first["results"]}, {"main_results", "proof_map"})
        self.assertTrue(all(r["semantic_mapping_status"] == "manual-mapping-pending"
                            and not r["composable"] for r in first["results"]))
        self.assertFalse(first["native_execution_added"])
        self.assertFalse(first["no_path_claimed"])
        self.assertIn("unread_parts", first["results"][0]["original_reading_context"])

    def test_empty_query_hit_is_not_a_no_path_result(self):
        result = backlog.query("a-no-such-original-question-T356-853643")
        self.assertEqual(result["results"], [])
        self.assertFalse(result["no_path_claimed"])
        for kwargs in (({"terms": "", "limit": 10}),
                       ({"terms": "filtration", "limit": True}),
                       ({"terms": '"unfinished', "limit": 10}),
                       ({"terms": "filtration", "library": "invented-library"})):
            with self.assertRaises(ValueError):
                backlog.query(**kwargs)

    def test_resolve_physically_reconstructs_advertised_slot(self):
        result = backlog.resolve(self.source_slot["slot_id"])
        self.assertEqual(result["physical_original_payload"], self.source_slot["original_payload"])
        self.assertEqual(result["receipt"], self.source_receipt)
        with self.assertRaises(ValueError):
            backlog.resolve("T356S-"+"0"*64)

    def test_documented_cli_coverage_and_query_recipes(self):
        script = str(backlog.ROOT / "apoly/theory356_intake_backlog.py")
        for arguments in (("coverage",), ("query", "filtration", "--paper-id", "2609.38002", "--kind", "proof_map", "--limit", "1")):
            result = subprocess.run([sys.executable, script, *arguments], cwd=backlog.ROOT,
                                    capture_output=True, text=True, check=True)
            packet = json.loads(result.stdout)
            self.assertEqual(packet["automatic_promotions"], 0)
            self.assertFalse(packet["composable"])
        self.assertEqual(packet["matching_slot_references"], 1)
        self.assertEqual(packet["results"][0]["slot_id"], self.source_slot["slot_id"])


if __name__ == "__main__":
    unittest.main()
