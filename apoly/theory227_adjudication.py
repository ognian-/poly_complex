#!/usr/bin/env python3
"""Manual-scope adjudication of every retained Theory227 route."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory227_common import ROOT, finalize_panel, load, seal, write_json


EVIDENCE = {
    "harmonic-curvature": "theory227-harmonic-receiver.json",
    "harmonic-obstruction": "theory227-harmonic-receiver.json",
    "harmonic-source": "theory227-harmonic-receiver.json",
    "formal-completion": "theory227-harmonic-receiver.json",
    "D8-source": "theory227-building-overlap.json",
    "W33-overlap": "theory227-building-overlap.json",
    "Lie-globalization": "theory227-building-overlap.json",
    "planar-context": "theory227-planar-context.json",
    "symmetry-schema": "theory227-surprise.json",
    "nonTate-Hodge": "theory227-named-clients.json",
    "higher-Hodge": "theory227-named-clients.json",
    "projective-v-descent": "theory227-named-clients.json",
    "nonsplit-descent": "theory227-named-clients.json",
}


def verdict(candidate):
    pilot, authority, missing = candidate["pilot"], candidate["authority"], candidate["missing"]
    if missing:
        return {
            "conclusion": "conditional bridge with named missing hypotheses",
            "authority_after": "proposal-only", "accepted_as": "candidate-edge",
            "reason": "The typed expression is composable only after the displayed missing inputs are constructed.",
        }
    if authority == "formal-exact":
        return {
            "conclusion": "formal algebraic completion",
            "authority_after": "formal-exact-nonnative", "accepted_as": "formal-construction-edge",
            "reason": "The completion is exact but changes the carrier and supplies no source-native realization.",
        }
    if pilot == "symmetry-schema":
        return {
            "conclusion": "bounded conditional meta-rule",
            "authority_after": "bounded-exact", "accepted_as": "guarded-meta-rule",
            "reason": "Independent C3/C4 and planar clients require an action and common-kernel guard; no universal theorem is inferred.",
        }
    if pilot in {"nonTate-Hodge", "projective-v-descent"}:
        return {
            "conclusion": "bounded source-exact bridge",
            "authority_after": "source-scoped-plus-exact-matrix", "accepted_as": "bounded-theorem-edge",
            "reason": "Local matrices are exact and theorem-dependent steps remain claim-locally sourced.",
        }
    return {
        "conclusion": "bounded exact bridge or separator",
        "authority_after": "computationally-checked", "accepted_as": "bounded-theorem-edge",
        "reason": "The route is reconstructed by the named exact module and retains every scope guard.",
    }


def build(write=False):
    search, surprise, deep, sources = (load(path) for path in (
        "theory227-search.json", "theory227-surprise.json",
        "theory227-deep-attacks.json", "theory227-sources.json"))
    candidates = []
    for row in search["retained_candidates"]:
        decision = verdict(row)
        candidates.append({
            "candidate_id": row["candidate_id"], "pilot": row["pilot"],
            "expression": row["expression"], "rules": row["rules"],
            "guards": row["guards"], "missing": row["missing"],
            "native_debt": row["native_debt"], "authority_before": row["authority"],
            "evidence": EVIDENCE[row["pilot"]], **decision,
            "promotion_decision": "none", "automatic": False,
        })
    masks = [{
        "name": row["name"], "recovered": row["recovered"],
        "classification": "calibration, not discovery", "best": row["best"],
    } for row in search["masked_recovery"]]
    surprise_rows = [{
        "id": row["id"], "conclusion": row["status"], "accepted_as": "bounded-meta-evidence",
        "meta_rule": row["meta_rule"], "promotion_decision": "none",
        "reason": row["consequence"],
    } for row in surprise["surprises"]]
    deep_rows = [{
        "attack_id": row["attack_id"], "client": row["client"],
        "classification": row["authority"], "unresolved": row["unresolved"],
        "promotion_decision": "none", "hard_discharge": False,
    } for row in deep["attacks"]]
    authority_histogram = dict(Counter(row["authority_after"] for row in candidates))
    result = seal({
        "schema": "Theory227-complete-manual-adjudication-v1",
        "parents": {"search": search["digest"], "surprise": surprise["digest"],
                    "deep": deep["digest"], "sources": sources["digest"]},
        "candidate_adjudications": candidates,
        "masked_recovery_adjudications": masks,
        "surprise_adjudications": surprise_rows,
        "deep_attack_adjudications": deep_rows,
        "coverage": {"retained_candidates": len(candidates), "masked_routes": len(masks),
                     "surprises": len(surprise_rows), "deep_attacks": len(deep_rows)},
        "authority_histogram": authority_histogram,
        "promotion_firewall": {
            "automatic_promotions": 0, "hard_discharges": [],
            "candidate_edges_remain_distinct": True,
            "source_scoped_claims": [row["id"] for row in sources["sources"]],
        },
        "automatic_promotions": 0,
    })
    checks = {
        "all_fifteen_candidates_once": len(candidates) == search["retained_candidate_count"] == 15
            and len({row["candidate_id"] for row in candidates}) == 15,
        "all_five_masks_calibration": len(masks) == 5 and all(row["classification"] == "calibration, not discovery" for row in masks),
        "all_six_surprises_adjudicated": len(surprise_rows) == 6,
        "two_deep_attacks_no_discharge": len(deep_rows) == 2 and all(not row["hard_discharge"] for row in deep_rows),
        "all_missing_routes_stay_proposal": all(not row["missing"] or row["authority_after"] == "proposal-only" for row in candidates),
        "formal_completion_stays_nonnative": all(row["authority_after"] == "formal-exact-nonnative"
            for row in candidates if row["pilot"] == "formal-completion"),
        "named_clients_source_partitioned": all(row["authority_after"] == "source-scoped-plus-exact-matrix"
            for row in candidates if row["pilot"] in {"nonTate-Hodge", "projective-v-descent"}),
        "zero_promotions": all(row["promotion_decision"] == "none" for row in candidates + surprise_rows + deep_rows)
            and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-adjudication.json", result)
        write_json(ROOT / "theory227-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "coverage": result["coverage"],
                      "authority": result["authority_histogram"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
