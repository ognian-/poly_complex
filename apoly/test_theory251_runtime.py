#!/usr/bin/env python3
"""Common-state proposal loop and one-feedback-round controls."""
import unittest

from mechanism_discovery import append_guard_certificate
from mechanism_runtime import (
    callback_adapter, contract_adapter, feedback_round, run_round,
    suggest_macro_rules,
)
from test_mechanism_discovery import CONTRACT, state


class RuntimeTests(unittest.TestCase):
    def prepared(self):
        s = state()
        return append_guard_certificate(
            s, guard="native-filler-unresolved",
            bindings={"boundary": "b", "observer": "o"},
            evidence="receiver-local-control", issuer="test-reviewer")

    def test_unlike_services_share_state_without_mathematical_mutation(self):
        s = self.prepared()
        memory = callback_adapter(
            "memory", "atlas-retrieval", "source-1", {"question"},
            lambda _: {"candidates": [{"family": "memory", "lineage": "orthogonal",
                                       "move": "inspect-source"}],
                       "partials": [], "rejections": [], "spent": {"queries": 1},
                       "authority": "retrieval-only"})
        result = run_round(s, [memory, contract_adapter([CONTRACT])],
                           round_id="first", protected_lineages={"orthogonal"},
                           protected_slots=1)
        self.assertEqual(len(result["reports"]), 2)
        self.assertEqual(result["state"]["objects"], s["objects"])
        self.assertEqual(result["state"]["guards"], s["guards"])
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(result["portfolio"][0]["family"], "memory")

    def test_feedback_uses_named_reviewed_candidate_and_affected_services(self):
        s = self.prepared()
        contracts = contract_adapter([CONTRACT])
        idle = callback_adapter(
            "unaffected-memory", "atlas-retrieval", "frozen", {"question"},
            lambda _: {"candidates": [], "authority": "retrieval-only"})
        first = run_round(s, [contracts, idle], round_id="one")
        candidate = first["portfolio"][0]["id"]
        next_round = feedback_round(
            first, {"id": "probe", "candidate_id": candidate,
                    "outcome": "narrowed-hypothesis", "evidence": "local-check",
                    "new_objects": {"c": {"sort": "Candidate", "category": "other"}}},
            [contracts, idle], round_id="two")
        self.assertEqual(next_round["skipped_services"], ["unaffected-memory"])
        self.assertIn("c", next_round["state"]["objects"])
        self.assertNotIn("c", first["state"]["objects"])
        self.assertEqual(len(next_round["state"]["events"]), 1)
        with self.assertRaises(ValueError):
            feedback_round(first, {"id": "bad", "candidate_id": "not-reviewed",
                                   "outcome": "inconclusive", "evidence": "none"},
                           [contracts], round_id="bad")

    def test_service_cannot_claim_theorem_authority(self):
        bad = callback_adapter(
            "bad", "atlas-retrieval", "x", {"objects"},
            lambda _: {"candidates": [], "authority": "proved-theorem"})
        with self.assertRaises(ValueError):
            run_round(self.prepared(), [bad], round_id="bad")

    def test_macro_keeps_literal_expansion_and_needs_two_contexts(self):
        rows = suggest_macro_rules([
            {"context": "Lie", "actions": ["fold", "retain-fibre"]},
            {"context": "RDIC", "actions": ["fold", "retain-fibre"]},
            {"context": "Hodge", "actions": ["quotient", "pullback"]},
        ])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["contexts"], ["Lie", "RDIC"])
        self.assertEqual(rows[0]["expansion"], ["fold", "retain-fibre"])
        self.assertIn("unproved", rows[0]["authority"])


if __name__ == "__main__":
    unittest.main()
