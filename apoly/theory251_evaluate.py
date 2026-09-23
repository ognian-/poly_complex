#!/usr/bin/env python3
"""Measured, leakage-audited case-level baseline; no invented efficacy rate."""
from __future__ import annotations

from collections import defaultdict
import json

from mechanism_evaluation import verify_freeze
from theory241_common import ROOT, file_digest, seal, write_json


ARMS = ("A-memory-reading", "B-reviewed-mechanisms", "C-abductive-partials")


def load(path):
    return json.loads((ROOT / path).read_text())


def build(write=False):
    frozen = load("theory251-freeze.json")
    verify_freeze(ROOT, frozen)
    pre = load("theory251-preprobe.json")
    feedback = load("theory251-feedback.json")
    reviews = load("theory251-controlled-review.json")
    plan = load("theory251-search-plan.json")
    allowed = {row["path"]: row["sha256"] for row in frozen["allowed_sources"]}
    card_map = {row["card_id"]: row for row in reviews["cards"]}
    cross = {case["case_id"]: case["card_crosswalk_sealed_for_review"]
             for case in pre["cases"]}
    assert len(card_map) == reviews["totals"]["cards"] == 7
    assert sum(row["actual_wall_seconds"] for row in card_map.values()) == 117
    for card in card_map.values():
        assert len(card["source_reads"]) <= reviews["source_file_cap_per_card"]
        for entry in card["source_reads"]:
            path = reviews["source_legend"][entry["source"]]
            assert path in allowed and file_digest(path) == allowed[path]
    fb = {case["case_id"]: case for case in feedback["cases"]}
    cases = []
    for row in pre["cases"]:
        cid = row["case_id"]
        source_cache = set()
        reviewed_cache = set()
        arms = {}
        crosswalk = defaultdict(list)
        for entry in cross[cid]:
            crosswalk[entry["arm"]].append(entry["card_id"])
        for arm in ARMS:
            data = row["arms"][arm]
            ids = sorted(set(crosswalk[arm]))
            unique_new = [card_map[key] for key in ids if key not in reviewed_cache]
            reviewed_cache.update(ids)
            all_sources = {reviews["source_legend"][src["source"]]
                           for key in ids for src in card_map[key]["source_reads"]}
            new_sources = all_sources - source_cache
            source_cache |= all_sources
            cpu_ms = sum(report["spent"]["actual_service_wall_ms"]
                         for report in data["reports"])
            arms[arm] = {
                "candidate_count_diagnostic_only": data["candidate_count"],
                "portfolio_card_ids": ids,
                "actual_service_wall_ms": round(cpu_ms, 3),
                "actual_blind_review_wall_seconds_if_exclusive": sum(
                    card_map[key]["actual_wall_seconds"] for key in ids),
                "incremental_unique_review_seconds_in_order": sum(
                    x["actual_wall_seconds"] for x in unique_new),
                "shared_review_card_ids_from_earlier_arm": sorted(
                    set(ids) - {x["card_id"] for x in unique_new}),
                "source_files_opened_by_reviewer": len(all_sources),
                "new_source_files_in_order": len(new_sources),
                "source_bytes_displayed_if_exclusive": sum(
                    src["displayed_bytes"] for key in ids
                    for src in card_map[key]["source_reads"]),
                "source_read_seconds": "not isolated; enclosed by card wall time",
                "checker_calls_in_review": 0,
                "new_first_origin_useful_families": 0,
                "review_outcomes": [{"card_id": key,
                                     "outcome": card_map[key]["outcome"],
                                     "novel": card_map[key]["novel_to_frozen_question"]}
                                    for key in ids],
            }
        d = fb[cid]
        previous_ids = {candidate["id"] for arm in ARMS
                        for candidate in row["arms"][arm]["portfolio"]}
        new_d = [candidate for candidate in d["portfolio"]
                 if candidate["id"] not in previous_ids]
        arms["D-probe-feedback"] = {
            "candidate_count_diagnostic_only": d["candidate_count"],
            "new_portfolio_candidates": len(new_d),
            "actual_service_wall_ms": round(sum(
                report["spent"]["actual_service_wall_ms"] for report in d["reports"]), 3),
            "actual_review_wall_seconds": "not run; no new portfolio candidate",
            "probe_event": d["event_id"],
            "changed_fields": d["changed_fields"],
            "new_first_origin_useful_families": 0,
        }
        cases.append({"case_id": cid, "equal_caps_and_frozen_source_access": True,
                      "equal_actual_spend": False,
                      "sequential_review_carryover": any(
                          arms[arm]["shared_review_card_ids_from_earlier_arm"]
                          for arm in ARMS),
                      "case_level_first_origin_search_gain": 0,
                      "arms": arms})
    receipt = seal({
        "schema": "Theory251-controlled-search-baseline-v1",
        "freeze_digest": frozen["digest"],
        "preprobe_digest": pre["digest"],
        "feedback_digest": feedback["digest"],
        "review_sha256": file_digest("theory251-controlled-review.json"),
        "same_equal_caps_each_arm": plan["equal_ceiling_per_case_per_arm"],
        "cases": cases,
        "reviewed_cards": len(card_map),
        "total_blind_review_wall_seconds": 117,
        "total_first_origin_search_useful_families": 0,
        "aggregate_efficacy_claim_allowed": False,
        "why_no_efficacy_claim": [
            "only three prospective cases; D is sequential on manual probe outcomes",
            "actual service and review effort differed sharply between arms",
            "B/C share some card reviews rather than independent equal-cost trials",
            "source-read seconds were bounded by card intervals, not independently timed",
            "no first-origin search construction survived independent receiver-local review",
        ],
        "leakage_audit": {
            "historical_future_proofs_withheld": "theory251-historical-leakage.json",
            "controlled_reviewer_saw_arm_crosswalk": False,
            "controlled_reviewer_saw_future_W33_result": False,
            "all_controlled_source_reads_in_frozen_pool": True,
            "weighted_fold_is_source_conditioned_calibration": True,
            "earlier_uncontrolled_advisory_review_not_used_for_cost_comparison": True,
        },
        "authority": "measured proposal visibility and source-local review, not theorem or gain-rate",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory251-evaluation.json", receipt)
    return receipt


if __name__ == "__main__":
    result = build(True)
    print({"digest": result["digest"], "cases": len(result["cases"]),
           "first_origin_search_families": result["total_first_origin_search_useful_families"]})
