#!/usr/bin/env python3
"""Work 2249: rank all bounded rule recipes with geometric features."""
from __future__ import annotations

import argparse
from itertools import permutations

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2249-valuation-coset-geometric-meta-grammar/v1"
ARCHIVE = "evidence/Valuation-coset-geometric-meta-grammar-v1.json"
RULES = ("Clip", "Excess", "Address", "Stabilizer", "DegreeDescent", "StokesCorrection")
REQUIRED = RULES[:4]


def score(route):
    missing = len(set(REQUIRED) - set(route))
    positions = {x: i for i, x in enumerate(route)}
    inversions = sum(positions[a] > positions[b] for i, a in enumerate(REQUIRED)
                     for b in REQUIRED[i + 1:] if a in positions and b in positions)
    degree_penalty = 2 if "DegreeDescent" in route and route[-1] != "DegreeDescent" else 0
    stokes_penalty = 3 if "StokesCorrection" in route and "Address" not in route else 0
    return 20 * missing + 3 * inversions + degree_penalty + stokes_penalty + len(route)


def disposition(route):
    present = set(route)
    if set(REQUIRED) <= present: return "global-packet-candidate"
    if {"Clip", "Excess", "Address"} <= present: return "addressed-local-only"
    if {"Clip", "Excess"} <= present: return "metric-only"
    return "incomplete/alternate"


def build(write: bool = False):
    routes = tuple(route for length in range(1, 5) for route in permutations(RULES, length))
    ranked = tuple(sorted(routes, key=lambda r: (score(r), r)))
    records = tuple({"rank": i + 1, "route": r, "score": score(r), "disposition": disposition(r)}
                    for i, r in enumerate(ranked))
    top = ranked[0]
    counts = {kind: sum(disposition(r) == kind for r in routes) for kind in {
        "global-packet-candidate", "addressed-local-only", "metric-only", "incomplete/alternate"
    }}
    checks = {
        "all_516_nonrepeating_recipes_generated": len(routes) == 516,
        "no_candidate_pruned": len(records) == len(routes) == len(set(routes)),
        "top_recipe_is_native_residual_order": top == REQUIRED,
        "all_global_packet_permutations_retained": counts["global-packet-candidate"] == 24,
        "local_only_candidates_retained": counts["addressed-local-only"] > 0,
        "metric_only_candidates_retained": counts["metric-only"] > 0,
        "hostile_and_incomplete_candidates_retained": counts["incomplete/alternate"] > 0,
        "score_does_not_set_disposition": all(record["disposition"] == disposition(record["route"]) for record in records),
        "curvature_requires_address_witness_in_score": score(("StokesCorrection",)) > score(("Address", "StokesCorrection")),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "heuristic visibility only; dispositions use prior native evidence",
        "rules": RULES, "candidate_count": len(routes), "top_route": top,
        "feature_weights": {"missing_coordinate": 20, "order_inversion": 3,
                            "degree_misplacement": 2, "unaddressed_Stokes": 3},
        "disposition_counts": counts,
        "candidates": records,
        "promotion_policy": "independent score-free reconstruction required",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

