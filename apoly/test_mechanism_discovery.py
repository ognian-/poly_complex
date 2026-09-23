#!/usr/bin/env python3
"""Finite hostile controls for the mechanism-to-discovery proposal service."""
import unittest

from mechanism_discovery import (
    append_probe, append_service_report, branch_question, match_contract, propose, validate_contract,
    validate_library,
)
from theory250_library import library as theory250_library


CONTRACT = {
    "id": "observer.refine-after-zero.v1", "family": "observer-refinement",
    "capability": "research-recipe",
    "roles": {"boundary": {"category": "boundary"},
              "observer": {"category": "observer"}},
    "relations": [["annihilated_by", "boundary", "observer"]],
    "axis_equalities": [["boundary", "observer", "coefficient"]],
    "required_guards": ["native-filler-unresolved"],
    "move": {"kind": "request-finer-observer"}, "preserves": ["boundary"],
    "forgets": [], "source": {"path": "work-1.md", "anchor": "Work", "lineage": "test"},
    "atlas_ids": [], "positive_instance": "test-positive",
    "hostile_instance": "test-hostile", "cheapest_test": "compute a second observer",
    "expansion": ["retain boundary", "test native filler separately"],
    "authority": "reviewed-recipe-not-theorem", "reviewed_by": "unit-test",
}


def state():
    return {
        "id": "unit-state", "question": "Is boundary natively filled?",
        "objects": {
            "b": {"category": "boundary", "sort": "CellBoundary",
                  "axes": {"coefficient": "Q"}},
            "o": {"category": "observer", "sort": "LinearObserver",
                  "axes": {"coefficient": "Q"}},
        },
        "relations": [["annihilated_by", "b", "o"]],
        "guards": {"native-filler-unresolved": "certified"},
        "events": [], "branches": [], "budgets": {"checker": 2, "manual": 1},
    }


class MechanismDiscoveryTests(unittest.TestCase):
    def test_library_needs_relations_and_source_anchor(self):
        validate_contract(CONTRACT)
        self.assertEqual(validate_library([CONTRACT])["families"], 1)
        bad = {**CONTRACT, "relations": [["x", "boundary", "missing"]]}
        with self.assertRaises(ValueError):
            validate_contract(bad)

    def test_relational_match_and_unknown_guard_debt(self):
        row = propose(state(), [CONTRACT])
        self.assertEqual(len(row["portfolio"]), 1)
        self.assertEqual(row["portfolio"][0]["guard_debt"], [])
        s = state()
        s["guards"]["native-filler-unresolved"] = "unknown"
        row = propose(s, [CONTRACT])
        self.assertEqual(row["portfolio"][0]["guard_debt"], ["native-filler-unresolved"])
        self.assertEqual(row["automatic_promotions"], 0)

    def test_wrong_coefficient_is_hard_rejection_not_analogy(self):
        s = state()
        s["objects"]["o"]["axes"]["coefficient"] = "F2"
        matches, rejected = match_contract(CONTRACT, s)
        self.assertEqual(matches, [])
        self.assertEqual(rejected[0]["reason"], "hard-axis-mismatch")

    def test_refuted_guard_blocks_even_when_relation_matches(self):
        s = state()
        s["guards"]["native-filler-unresolved"] = "refuted"
        row = propose(s, [CONTRACT])
        self.assertEqual(row["portfolio"], [])
        self.assertIn("hard-guard-refuted", [r["reason"] for r in row["rejections"]])

    def test_missing_role_only_proposal_question(self):
        contract = {**CONTRACT,
                    "roles": {**CONTRACT["roles"], "filler": {"sorts": ["NativeFiller"]}}}
        strict = propose(state(), [contract], allow_missing=False)
        abductive = propose(state(), [contract], allow_missing=True)
        self.assertEqual(strict["portfolio"], [])
        self.assertEqual(abductive["portfolio"][0]["missing_roles"], ("filler",))
        self.assertEqual(abductive["portfolio"][0]["authority"],
                         "proposal-only; manual receiver-local adjudication required")

    def test_probe_is_append_only_and_changes_next_round(self):
        s = state()
        s["guards"]["native-filler-unresolved"] = "unknown"
        before = propose(s, [CONTRACT])["portfolio"][0]
        nxt = append_probe(s, {"id": "probe-1", "candidate_id": before["id"],
                               "outcome": "narrowed-hypothesis", "evidence": "finite-check",
                               "guard_updates": {"native-filler-unresolved": "certified"}})
        self.assertEqual(s["guards"]["native-filler-unresolved"], "unknown")
        self.assertEqual(len(nxt["events"]), 1)
        self.assertEqual(propose(nxt, [CONTRACT])["portfolio"][0]["guard_debt"], [])
        with self.assertRaises(ValueError):
            append_probe(nxt, {"id": "probe-1", "candidate_id": before["id"],
                               "outcome": "inconclusive", "evidence": "duplicate"})

    def test_probe_adds_fresh_typed_object_without_rewriting_frozen_question(self):
        s = state()
        event = {"id": "new-witness", "candidate_id": "proposal-1",
                 "outcome": "exact-positive", "evidence": "exact-receipt",
                 "new_objects": {"c": {"sort": "CandidateClass",
                                       "category": "candidate_class"}},
                 "new_relations": [["killed_by_first_ivhs", "c", "o"]]}
        nxt = append_probe(s, event)
        self.assertNotIn("c", s["objects"])
        self.assertIn(["killed_by_first_ivhs", "c", "o"], nxt["relations"])
        with self.assertRaises(ValueError):
            append_probe(s, {**event, "id": "overwrite",
                             "new_objects": {"b": {"sort": "Wrong",
                                                   "category": "candidate_class"}}})

    def test_changed_question_retains_comparison_debt(self):
        s = state()
        next_state = branch_question(s, {"id": "relative-receiver",
                                        "question": "Does a relative filler exist?",
                                        "comparison_obligation": "compare relative to native"})
        self.assertEqual(s["branches"], [])
        self.assertEqual(next_state["branches"][0]["parent_question"], s["question"])
        self.assertEqual(next_state["branches"][0]["status"], "proposal-only")

    def test_service_report_is_nonpromoting_append_only_observation(self):
        s = state()
        report = {"id": "memory-1", "service": "atlas-retrieval",
                  "source_digest": "frozen-digest", "scope": "test context",
                  "candidates": ["atlas-id"], "partials": [], "rejections": [],
                  "spent": {"queries": 1}, "authority": "retrieval-only"}
        nxt = append_service_report(s, report)
        self.assertNotIn("service_reports", s)
        self.assertEqual(nxt["service_reports"][0]["candidates"], ["atlas-id"])
        self.assertEqual(nxt["objects"], s["objects"])
        with self.assertRaises(ValueError):
            append_service_report(nxt, report)
        with self.assertRaises(ValueError):
            append_service_report(s, {**report, "authority": "proved-theorem"})

    def test_family_diverse_portfolio(self):
        variants = [{**CONTRACT, "id": f"observer.refine.{i}",
                     "family": "observer-refinement"} for i in range(5)]
        variants.append({**CONTRACT, "id": "boundary.probe", "family": "boundary-probe"})
        row = propose(state(), variants, portfolio_limit=2)
        self.assertEqual({x["family"] for x in row["portfolio"]},
                         {"observer-refinement", "boundary-probe"})
        self.assertEqual(row["visibility"]["truncated_portfolio"], 4)

    def test_exact_finite_checker_does_not_promote_native_spectrum(self):
        contract = {**CONTRACT, "id": "spectral.finite-moment",
                    "family": "finite-spectral",
                    "capability": "checked-instance", "checker": "finite-trace-first-moment",
                    "roles": {"left": {"sorts": ["FiniteTraceSpectrum"]},
                              "right": {"sorts": ["FiniteTraceSpectrum"]}},
                    "relations": [["same_coarse_observer", "left", "right"]],
                    "axis_equalities": [["left", "right", "coefficient"]],
                    "required_guards": ["finite-positive-spectrum"]}
        s = state()
        s["objects"] = {
            "a": {"sort": "FiniteTraceSpectrum", "axes": {"coefficient": "Q"},
                  "data": {"atoms": [["1/6", "0"], ["1/3", "1"], ["1/2", "4"]]}},
            "b": {"sort": "FiniteTraceSpectrum", "axes": {"coefficient": "Q"},
                  "data": {"atoms": [["1/6", "0"], ["5/6", "2"]]}},
        }
        s["relations"] = [["same_coarse_observer", "a", "b"]]
        s["guards"] = {"finite-positive-spectrum": "certified"}
        row = propose(s, [contract])
        checked = row["portfolio"][0]["local_check"]
        self.assertTrue(checked["same_coarse"])
        self.assertTrue(checked["separated_by_first_moment"])
        self.assertIn("supplied atoms only", checked["authority"])
        self.assertEqual(row["automatic_promotions"], 0)

    def test_hodge_same_family_guard_is_binding_sensitive(self):
        contract = next(row for row in theory250_library()
                        if row["id"] == "obstruction.kernel-reformulation.v1")
        s = state()
        s["objects"] = {
            "class": {"sort": "FlatRationalClass", "category": "class",
                      "axes": {"family": "wrong-family"}},
            "direction": {"sort": "MixedOcticDirection", "category": "deformation",
                          "axes": {"family": "target-family"}},
        }
        s["relations"] = [["obstructed_along", "class", "direction"]]
        s["guards"] = {"same-family-IVHS": "certified",
                       "rational-orbit-control": "certified"}
        row = propose(s, [contract])
        self.assertEqual(row["portfolio"], [])
        self.assertIn("hard-axis-mismatch", [x["reason"] for x in row["rejections"]])


if __name__ == "__main__":
    unittest.main()
