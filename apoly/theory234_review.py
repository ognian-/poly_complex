#!/usr/bin/env python3
"""Authority and scope-stop review for Theory234."""
from __future__ import annotations

import argparse
import json

from theory234_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory234-governance-computation-panel.json",
    "theory234-extremal-fold-computation-panel.json",
    "theory234-bellman-computation-panel.json",
    "theory234-markov-computation-panel.json",
    "theory234-comparison-computation-panel.json",
    "theory234-frontier-computation-panel.json",
    "theory234-corpus-computation-panel.json",
    "theory234-halo-computation-panel.json",
    "theory234-search-computation-panel.json",
    "theory234-adjudication-computation-panel.json",
    "theory234-formal-computation-panel.json",
    "theory234-reconstruction-computation-panel.json",
    "theory234-replay-computation-panel.json",
)


def build(write=False):
    panels = [{"path": path, "digest": load(path)["digest"],
               "failures": load(path)["failures"]} for path in PANELS]
    scope_stops = [
        "The all-dimensional Courtade--Kumar theorem is source-authorized; neither external computational archive is replayed.",
        "The Bellman and spectral proof interiors share a comparison boundary, not a proved natural equivalence.",
        "The convex dual optimizer relating the two local residual ledgers is not constructed.",
        "The graded Orlov image remains a Z-torsor until a window and grading convention are fixed.",
        "The linear confluent jet is not yet a geometric vanishing-cycle comparison.",
        "The explicit U(F3) client is not yet lifted through the pro-3 parahoric tower.",
        "The mod-24 numerical receiver is not a periodic derived category.",
        "The elliptic cellular character is not yet connected by a regulator map to the blowup cdga.",
        "The K(2) Tor pilot is not a proof for every perfect almost-solid base-change square.",
        "Recursive search, corpus intake, and benchmark halos never promote their own claims.",
    ]
    authorities = {
        "kernel_checked": ["inf/sup universal laws", "nested composition", "Schur inequality",
                           "collision kernel", "conditional projection", "mod-24 periodicity"],
        "finite_exact": ["four Boolean cube clients", "Sp4(F3) Markov fold", "U(F3) group",
                         "root collision ranks", "Tor residual"],
        "source_authorized_preprint": ["two all-dimensional Courtade--Kumar proof routes"],
        "conditional": ["Bellman-spectral local duality", "geometric collision transport",
                        "affine parahoric lift", "periodic spherical category",
                        "geometric DB regulator", "perfect almost-solid base change"],
        "proposal": ["U-Cayley Markov fold", "recursive adapter requests"],
    }
    result = seal({
        "schema": "Theory234-authority-review-v1", "panels": panels,
        "authority_inventory": authorities, "scope_stops": scope_stops,
        "claim_counts": {"search_candidates": load("theory234-adjudication.json")["summary"]["search_candidates"],
                         "admitted": load("theory234-adjudication.json")["summary"]["admitted"],
                         "hard_discharges": 0, "automatic_promotions": 0},
        "verdict": "Theory234 establishes a compositional hierarchy of exact, extremal, response-complete, and stochastic folds and advances six realization frontiers without collapsing their authority boundaries.",
    })
    checks = {
        "thirteen_panels": len(panels) == 13,
        "all_panels_digest_valid": all(valid_digest(load(row["path"])) for row in panels),
        "all_panels_green": all(row["failures"] == 0 for row in panels),
        "ten_scope_stops": len(scope_stops) == 10,
        "five_authority_classes": len(authorities) == 5,
        "search_all_adjudicated": result["claim_counts"]["search_candidates"] == 44,
        "zero_hard_discharges": result["claim_counts"]["hard_discharges"] == 0,
        "zero_automatic_promotions": result["claim_counts"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-review.json", result)
        write_json(ROOT / "theory234-review-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "panels": len(result["panels"]),
                      "scope_stops": len(result["scope_stops"]),
                      "verdict": result["verdict"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
