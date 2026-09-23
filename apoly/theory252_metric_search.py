#!/usr/bin/env python3
"""Frozen Q3 proposal arms; proposals cannot promote metric descent."""
from __future__ import annotations

import argparse

from mechanism_runtime import callback_adapter, feedback_round, run_round
from theory241_common import ROOT, file_digest, load, seal, write_json


def state():
    frozen = load("theory252-search-freeze.json")
    q3 = next(q for q in frozen["questions"] if q["id"] == "Q3-native-graph-metric-descent")
    return {
        "id": q3["id"], "question": q3["question"],
        "objects": {
            **{f"G{i}": {"sort": "UnitGraphChart", "category": "graph-chart",
                           "axes": {"metric": "shortest-path-unit", "authority": "input"}}
               for i in range(1, 4)},
            "O12": {"sort": "IsometricOverlap", "category": "overlap"},
            "O13": {"sort": "IsometricOverlap", "category": "overlap"},
            "O23": {"sort": "IsometricOverlap", "category": "overlap"},
        },
        "relations": [
            ["injects_isometrically_into", "O12", "G1"],
            ["injects_isometrically_into", "O12", "G2"],
            ["injects_isometrically_into", "O13", "G1"],
            ["injects_isometrically_into", "O13", "G3"],
            ["injects_isometrically_into", "O23", "G2"],
            ["injects_isometrically_into", "O23", "G3"],
        ],
        "guards": {"pairwise-isometry": "certified", "triple-cocycle": "certified",
                   "native-global-realization": "unknown", "no-cross-chart-shortcut": "unknown"},
        "events": [], "branches": [],
        "budgets": {"cards_per_arm": 2, "exact_probe_requests": 1,
                    "review_seconds_per_arm": 120},
        "source_versions": {"atlas": frozen["atlas_target_digest"],
                            "grammar": frozen["grammar_target_digest"]},
    }


def retrieval(s):
    x = load("theory252-search-retrieval.json")["queries"][0]
    rows = x["strict"][:2]
    return {
        "candidates": [
            {"family": "lexical-atlas-pointer", "lineage": "generic-atlas",
             "move": "inspect-source-address", "atlas_ids": row["ids"],
             "cheapest_test": "check if source actually constructs a finite graph-metric gluing map",
             "guard_debt": ["source-mechanism-unreviewed", "native-global-realization"]}
            for row in rows],
        "partials": [], "rejections": [],
        "spent": {"index_queries": 1, "coarse_records": x["stages"]["coarse_records"],
                  "retrieved_strict": len(x["strict"]), "cards": len(rows),
                  "exact_checker_calls": 0},
        "visibility": {"strict": len(x["strict"]),
                       "multi_input": len(x["multi_input"]),
                       "generic_guard_false_positive_risk": True},
        "authority": "retrieval-only",
    }


def contracts(s):
    # The two *new* target-grammar productions are weighted-fibre and
    # pointwise-kernel recipes. Neither has a graph-metric input sort.
    grammar = [row["payload"] for row in (
        __import__("json").loads(line) for line in
        (ROOT / "atlas-deltas/theory251/grammar.jsonl").read_text().splitlines())]
    assert len(grammar) == 2
    wrong_sort = [row["id"] for row in grammar]
    return {"candidates": [], "partials": [],
            "rejections": [{"rule_ids": wrong_sort,
                            "reason": "hard-input-sort-mismatch: no finite graph metric chart"}],
            "spent": {"reviewed_contracts": 2, "cards": 0,
                      "exact_checker_calls": 0},
            "visibility": {"reviewed": 2, "matched": 0},
            "authority": "proposal-only"}


def abduction(s):
    has_witness = "shortcut-witness" in s["objects"]
    if not has_witness:
        rows = [
            {"family": "native-amalgam-question", "lineage": "metric/descent",
             "move": "construct-vertex-pushout-with-native-chart-edges",
             "guard_debt": ["native-global-realization", "no-cross-chart-shortcut"],
             "cheapest_test": "compare each chart's distance matrix with the pushout union"},
            {"family": "metric-residual-question", "lineage": "metric/fold",
             "move": "retain-each-chart-distance-as-residual-if-union-shortens-it",
             "guard_debt": ["native-global-realization"],
             "cheapest_test": "find one exact shortened pair, or certify none in the bounded input"},
        ]
    else:
        rows = [
            {"family": "shortcut-guard-refinement", "lineage": "metric/descent",
             "move": "require-the-union-graph-to-restrict-isometrically-to-every-chart",
             "guard_debt": ["unbounded-native-realization"],
             "cheapest_test": "prove the union criterion under precise edge-retention assumptions"},
            {"family": "metric-residual-question", "lineage": "metric/fold",
             "move": "retain-shortened-chart-pairs-and-their-shortcut-paths",
             "guard_debt": ["effective-residual-transport"],
             "cheapest_test": "reconstruct one chart distance from retained path deficit"},
        ]
    return {"candidates": rows, "partials": [], "rejections": [],
            "spent": {"rule_templates": 2, "cards": len(rows),
                      "exact_checker_calls": 0},
            "visibility": {"typed_questions": len(rows)},
            "authority": "proposal-only"}


def adapters():
    return [
        callback_adapter("A-atlas-retrieval", "atlas-retrieval",
                         file_digest("theory252-search-retrieval.json"),
                         {"question"}, retrieval),
        callback_adapter("B-reviewed-contracts", "contract-proposal",
                         file_digest("atlas-deltas/theory251/grammar.jsonl"),
                         {"question"}, contracts),
        callback_adapter("C-abductive-partials", "abductive-question",
                         file_digest("theory252-search-freeze.json"),
                         {"objects", "relations", "guards"}, abduction),
    ]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--first", action="store_true")
    p.add_argument("--feedback", action="store_true")
    args = p.parse_args()
    if args.feedback:
        first = load("theory252-search-first.json")["round"]
        exact = load("theory252-metric-descent.json")
        assert exact["exact"]["shortened_pairs"]
        candidate = next(row for row in first["portfolio"]
                         if row["family"] == "metric-residual-question")
        event = {
            "id": "t252-q3-shortcut-probe",
            "candidate_id": candidate["id"],
            "outcome": "exact-counterexample",
            "evidence": "theory252-metric-descent.json",
            "new_objects": {"shortcut-witness": {
                "sort": "FiniteGraphMetricCounterexample",
                "category": "metric-witness",
                "axes": {"coefficient": "integer-unit", "authority": "exact-bounded"}}},
            "new_relations": [["shortens_chart_distance", "shortcut-witness", "G3"]],
            "scope": "specific five-vertex witness; not all finite graph charts",
        }
        result = feedback_round(first, event, adapters(),
                                round_id="t252-q3-feedback", portfolio_limit=6,
                                protected_lineages={"metric/descent", "metric/fold"},
                                protected_slots=2)
        assert result["automatic_promotions"] == 0
        packet = seal({"schema": "Theory252-Q3-feedback-round-v1",
                       "first_round_digest": load("theory252-search-first.json")["digest"],
                       "probe_digest": exact["digest"], "round": result,
                       "first_origin_claim": "none; feedback is probe-conditioned and templates are authored",
                       "automatic_promotions": 0})
        write_json(ROOT / "theory252-search-feedback.json", packet)
        print(packet["digest"])
        return
    if not args.first:
        p.error("choose --first or --feedback")
    result = run_round(state(), adapters(), round_id="t252-q3-first",
                       portfolio_limit=6, protected_lineages={"metric/descent", "metric/fold"},
                       protected_slots=2)
    assert result["automatic_promotions"] == 0
    packet = seal({"schema": "Theory252-Q3-first-round-v1",
                   "freeze_sha256": file_digest("theory252-search-freeze.json"),
                   "retrieval_sha256": file_digest("theory252-search-retrieval.json"),
                   "round": result, "first_origin_claim": "none; abduction templates are authored",
                   "automatic_promotions": 0})
    write_json(ROOT / "theory252-search-first.json", packet)
    print(packet["digest"])


if __name__ == "__main__":
    main()
