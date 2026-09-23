#!/usr/bin/env python3
"""Actual-cost, leakage and blind-card regression controls."""
from hashlib import sha256
from pathlib import Path
import tempfile
import unittest

from mechanism_evaluation import (
    ARMS, blind_review_card, evaluate_arms, freeze_inputs,
    historical_source_visible, spend_summary, verify_freeze,
)


class EvaluationTests(unittest.TestCase):
    def test_freeze_detects_changed_code_and_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("atlas", "grammar", "questions", "instructions", "engine", "source"):
                (root / name).write_text(name)
            source_sha = sha256(b"source").hexdigest()
            freeze = freeze_inputs(root, baseline_commit="commit-1",
                                   atlas_manifest="atlas", grammar_manifest="grammar",
                                   question_path="questions", reviewer_instructions="instructions",
                                   code_paths=["engine"],
                                   allowed_sources=[{"path": "source", "sha256": source_sha}])
            verify_freeze(root, freeze)
            (root / "engine").write_text("changed")
            with self.assertRaisesRegex(ValueError, "frozen input changed"):
                verify_freeze(root, freeze)

    def test_blind_card_strips_engine_labels_not_guards(self):
        card = blind_review_card({"id": "q", "question": "exact obstacle"},
                                 {"id": "c", "family": "fold", "move": "retain-fibre",
                                  "guard_debt": ["native-map"], "score": 99,
                                  "arm": "D-probe-feedback", "future_label": "answer"})
        self.assertNotIn("score", card)
        self.assertNotIn("arm", card)
        self.assertIn("native-map", card["hard_mismatch_or_guard_debt"]["guard"])

    def test_spend_logs_actuals_and_rejects_unpinned_source(self):
        allowed = {"source": "sha"}
        caps = {"source_files": 1, "checker_calls": 1, "manual_slots": 1}
        events = [{"id": "s", "kind": "source-read", "path": "source",
                   "sha256": "sha", "line_range": [1, 4], "bytes_read": 20,
                   "actual_seconds": 3.4},
                  {"id": "c", "kind": "checker", "checker_id": "finite",
                   "input_digest": "input", "actual_seconds": 0.1},
                  {"id": "m", "kind": "manual-review", "reviewer": "R",
                   "card_id": "card", "actual_seconds": 9.0}]
        row = spend_summary(events, allowed_sources=allowed, caps=caps)
        self.assertEqual(row["source_seconds"], 3.4)
        self.assertEqual(row["manual_seconds"], 9.0)
        bad = [dict(events[0], sha256="other"), *events[1:]]
        with self.assertRaises(ValueError):
            spend_summary(bad, allowed_sources=allowed, caps=caps)

    def test_equal_caps_are_not_equal_actual_spend_or_discovery_rate(self):
        case = {"id": "prospective", "kind": "prospective"}
        caps = {"source_files": 1, "checker_calls": 1, "manual_slots": 1}
        runs = []
        for index, arm in enumerate(ARMS):
            runs.append({"case_id": "prospective", "arm": arm, "caps": caps,
                         "allowed_sources": {"source": "sha"},
                         "spend_events": [{"id": str(index), "kind": "manual-review",
                                           "reviewer": "R", "card_id": "c",
                                           "actual_seconds": index + 1}],
                         "reviews": [{"family": "fold", "outcome": "actionable-question",
                                      "evidence": "bounded review", "first_origin": True}]})
        report = evaluate_arms([case], runs, frozen_access={"source": "sha"})
        self.assertFalse(report["cases"][0]["equal_actual_spend"])
        self.assertFalse(report["aggregate_efficacy_claim_allowed"])
        self.assertEqual(report["cases"][0]["arms"][ARMS[0]]["first_origin_useful_families"], 1)

    def test_historical_cutoff_reads_old_git_tree(self):
        root = Path(__file__).resolve().parent.parent
        old = historical_source_visible(root, "37331696", "theory244-cone-correspondence.md")
        self.assertFalse(old["visible"])
        known = historical_source_visible(root, "37331696", "theory243-orthogonal-candidate.md")
        self.assertTrue(known["visible"])
        self.assertIn("historical debugging", known["authority"])


if __name__ == "__main__":
    unittest.main()
