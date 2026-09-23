#!/usr/bin/env python3
"""Focused hostile controls for constructor and coarse-retrieval visibility."""
from __future__ import annotations

import sqlite3
import unittest

from atlas_search_driver_v2 import (
    AdaptiveAtlasSearchDriver, AtlasSearchQueryV2, SearchRecordV2,
)
from theory245_sketch_v3 import Chart, Constructor, Rule, Seed, port, run_chart


class ConstructorVisibilityTests(unittest.TestCase):
    def test_irrelevant_same_sort_seed_keeps_separate_proposal_question(self):
        wanted = port("AuditCarrier", obj="wanted-X")
        absent = Constructor([], ())
        rows = absent.solve(wanted)
        self.assertEqual(len(rows), 1)
        self.assertEqual(len(rows[0]["holes"]), 1)
        self.assertEqual(absent.proposal_questions, [])

        wrong = Seed("unrelated", port("AuditCarrier", obj="unrelated-X"),
                     "hostile-fixture", "hostile")
        constructor = Constructor([wrong], ())
        self.assertEqual(constructor.solve(wanted), [])
        self.assertEqual([x["reason"] for x in constructor.rejections],
                         ["hard-type-unification"])
        self.assertEqual(len(constructor.proposal_questions), 1)
        question = constructor.proposal_questions[0]
        self.assertEqual(question["expected"], wanted)
        self.assertEqual(question["status"], "no-compatible-visible-producer")
        self.assertEqual(question["authority"], "proposal-only-not-executable")
        self.assertEqual(question["visible_same_sort_seeds"], ["unrelated"])
        self.assertTrue(question["does_not_discharge_hard_rejections"])

    def test_irrelevant_same_sort_rule_and_wrong_branch_are_not_laundered(self):
        wanted = port("AuditCarrier", branch="ordered", obj="wanted-X")
        wrong_seed = Seed("wrong-branch", port("AuditCarrier", branch="coarse",
                                               obj="wanted-X"), "hostile", "hostile")
        wrong_rule = Rule("WrongObjectProducer", (),
                          port("AuditCarrier", branch="ordered", obj="other-X"),
                          "atom", "hostile", "hostile")
        constructor = Constructor([wrong_seed], (wrong_rule,))
        self.assertEqual(constructor.solve(wanted), [])
        self.assertEqual({x["reason"] for x in constructor.rejections},
                         {"hard-type-unification", "hard-output-unification"})
        self.assertEqual(constructor.proposal_questions[0]["visible_same_sort_rules"],
                         ["WrongObjectProducer"])
        self.assertEqual(constructor.proposal_questions[0]["status"],
                         "no-compatible-visible-producer")

    def test_oversized_skeleton_is_retained_but_not_expanded_or_executed(self):
        target = port("FiveInputGoal", obj="wanted-X")
        missing = port("MissingWitness", obj="wanted-X")
        rule = Rule("NeedFive", (missing,) * 5, target,
                    "five-input-test", "hostile-fixture", "proposal-only")
        constructor = Constructor([], (rule,))
        self.assertEqual(constructor.solve(target), [])
        self.assertEqual(constructor.calls, 5)  # target plus four missing inputs
        self.assertEqual(constructor.overflow_pruned_count, 1)
        self.assertEqual(len(constructor.overflow_partials), 1)
        overflow = constructor.overflow_partials[0]
        self.assertEqual(overflow["pruning_reason"], "max-holes-exceeded")
        self.assertEqual(overflow["independent_obligation_count"], 4)
        self.assertEqual(len({hole["id"] for hole in overflow["holes"]}), 4)
        self.assertEqual([x["expected"] for x in overflow["holes"]], [missing] * 4)
        self.assertEqual([x["expected"] for x in overflow["unexpanded_inputs"]],
                         [missing])
        self.assertEqual(overflow["skeleton_rules"], ["NeedFive"])
        self.assertEqual(overflow["proposed_step"]["inputs"], [missing] * 5)
        self.assertEqual(overflow["proposed_step"]["output"], target)
        self.assertEqual(overflow["confirmed_steps"], [])
        self.assertEqual(overflow["authority"], "proposal-only-not-executable")
        self.assertEqual(constructor.proposal_questions[0]["status"],
                         "stopped-by-search-budget")

        chart = Chart("overflow-hostile", target, (), (), "test only")
        result = run_chart(chart, {}, rules=(rule,))
        self.assertEqual(result["candidate_count"], 0)
        self.assertEqual(result["packets"], [])
        self.assertEqual(result["overflow_pruned_count"], 1)
        self.assertEqual(result["overflow_partials"][0]["independent_obligation_count"], 4)

    def test_theory248_blind_relative_regression(self):
        from theory248_search import CHARTS, RULES, SEEDS

        constructor = Constructor([SEEDS["fixed-residual"]], RULES,
                                  CHARTS[0].certified_guards)
        self.assertEqual(constructor.solve(CHARTS[0].target), [])
        self.assertEqual(constructor.rejections, [])
        self.assertEqual(constructor.overflow_pruned_count, 1)
        overflow = constructor.overflow_partials[0]
        self.assertEqual(overflow["rule"], "JoinOnSameSplitPencil")
        self.assertEqual(overflow["independent_obligation_count"], 4)
        self.assertEqual(len(overflow["unexpanded_inputs"]), 1)

    def test_only_explicit_unrestricted_same_context_occurrence_can_share(self):
        term = port("SharedWitness", obj="wanted-X")
        first = {"id": "?a", "expected": term}
        second = {"id": "?b", "expected": term}
        self.assertEqual(Constructor.obligation_count([first, second], {}), 2)
        shared = {"obligation_id": "w", "context": "wanted-X",
                  "occurrence": "same-demand", "resource": "unrestricted"}
        self.assertEqual(Constructor.obligation_count(
            [{**first, "share": shared}, {**second, "share": shared}], {}), 1)
        self.assertEqual(Constructor.obligation_count(
            [{**first, "share": shared},
             {**second, "share": {**shared, "resource": "linear"}}], {}), 2)
        self.assertEqual(Constructor.obligation_count(
            [{**first, "share": shared},
             {**second, "share": {**shared, "context": "other-X"}}], {}), 2)
        self.assertEqual(Constructor.obligation_count(
            [{**first, "share": shared},
             {**second, "share": {**shared, "occurrence": "another-demand"}}], {}), 2)


class _AtlasIndex:
    def __init__(self, connection):
        self.connection = connection


class CoarseRetrievalVisibilityTests(unittest.TestCase):
    @staticmethod
    def make_driver(reverse=False):
        connection = sqlite3.connect(":memory:")
        connection.executescript("""
            CREATE TABLE records(id TEXT PRIMARY KEY, lineage TEXT, name TEXT, carrier TEXT);
            CREATE TABLE features(record_id TEXT, token TEXT);
            CREATE TABLE route_steps(record_id TEXT, token TEXT);
            CREATE TABLE guards(record_id TEXT, token TEXT);
        """)
        records = ([(f"alpha-{index:03}", "alpha") for index in range(200)] +
                   [(f"beta-{index:03}", "beta") for index in range(2)] +
                   [("gamma-000", "gamma")])
        for rid, lineage in reversed(records) if reverse else records:
            connection.execute("INSERT INTO records VALUES (?,?,?,?)",
                               (rid, lineage, "opaque", "opaque"))
            connection.execute("INSERT INTO features VALUES (?,?)", (rid, "needle"))
            connection.execute("INSERT INTO features VALUES (?,?)", (rid, "needle-again"))
        driver = object.__new__(AdaptiveAtlasSearchDriver)
        driver.atlas = _AtlasIndex(connection)
        driver.overlay = {}
        driver._overlay_neighbors = {}
        driver._record_cache = {
            rid: SearchRecordV2(rid, "nodes", "opaque", lineage, set(),
                                {"needle"}, set(), set(), {})
            for rid, lineage in records
        }
        return driver

    def test_lineage_round_robin_is_stable_and_logs_cap_loss(self):
        forward = self.make_driver()
        reverse = self.make_driver(reverse=True)
        try:
            ids, receipt = forward._coarse_match_ids("features", "%needle%")
            reverse_ids, reverse_receipt = reverse._coarse_match_ids("features", "%needle%")
            self.assertEqual(ids, reverse_ids)
            self.assertEqual(receipt, reverse_receipt)
            self.assertEqual(len(ids), 192)
            self.assertEqual(ids[:3], ["alpha-000", "beta-000", "gamma-000"])
            self.assertIn("beta-001", ids)
            self.assertEqual(receipt["matched_records"], 203)
            self.assertEqual(receipt["selected_lineages"], 3)
            self.assertEqual(receipt["omitted_by_slice_cap"], 11)
            self.assertNotIn("alpha-199", ids)
        finally:
            forward.atlas.connection.close()
            reverse.atlas.connection.close()

    def test_explicit_seed_bypasses_slice_cap_and_receipt_is_not_unique_loss(self):
        driver = self.make_driver()
        try:
            query = AtlasSearchQueryV2.from_dict({
                "name": "cap-hostile", "channels": [["alpha-199"]],
                "required_tokens": ["needle"], "mask_labels": True,
                "hops": 0,
            })
            universe = driver._coarse_universe(query)
            self.assertIn("alpha-199", {row.id for row in universe})
            selection = driver._coarse_selection
            self.assertEqual(selection["method"], "lineage-round-robin-then-id/v1")
            self.assertEqual(selection["slice_limit"], 192)
            self.assertTrue(selection["explicit_and_local_seed_ids_bypass_cap"])
            feature_slice = next(row for row in selection["slices"]
                                 if row["token"] == "needle" and row["source"] == "features")
            self.assertEqual(feature_slice["omitted_by_slice_cap"], 11)
        finally:
            driver.atlas.connection.close()


if __name__ == "__main__":
    unittest.main()
