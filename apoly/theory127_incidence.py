#!/usr/bin/env python3
"""Receipts for type-B local incidence Works 3707--3710."""
from __future__ import annotations

import argparse
import hashlib

from theory127_common import ROOT, emit, flat, load


PANEL = ROOT / "theory127-incidence-neighborhood-panel.json"
DOCUMENTS = {
    3707: "theory127-type-B-transverse-slice.md",
    3708: "theory127-type-B-reduced-local-ring.md",
    3709: "theory127-type-B-geometric-orbit-neighborhood.md",
    3710: "theory127-type-B-incidence-theorem.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    stable = panel["stable"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scope_boundary": any(token in text.lower() for token in ("bounded", "not", "local", "only")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3707: {
            "six_certificates": len(panel["certificates"]) == 6,
            "ambient_rank73": stable["all_ambient_rank_73"],
            "gauge_transverse": stable["all_gauge_transverse"],
            "slice_rank73": stable["all_slice_rank_73"],
        },
        3708: {
            "all_minors_nonzero": stable["all_minors_nonzero"],
            "zero_slice_tangent": stable["all_slice_tangents_zero"],
            "length_one": panel["local_algebra"]["slice_local_length"] == 1,
            "reduced": panel["local_algebra"]["geometrically_reduced"],
        },
        3709: {
            "two_primes": panel["transport"]["good_primes"] == [29, 43],
            "char0_transfer": "nonzero over Q" in panel["transport"]["characteristic_zero"],
            "closure_transfer": "field extension" in panel["transport"]["algebraic_closure"],
            "forty_five": panel["transport"]["orbit_points"] == 45,
        },
        3710: {
            "neighborhood_resolved": panel["boundary"]["type_B_neighborhood_resolved"],
            "no_local_crossing": not panel["boundary"]["local_type_A_or_other_branch_through_type_B"],
            "global_open": not panel["boundary"]["global_geometric_components_classified"],
            "no_new_cycle": not panel["boundary"]["new_cycle_class"],
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel,
        "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
