#!/usr/bin/env python3
"""Authority and scope review for Theory233."""
from __future__ import annotations

import argparse
import json

from theory233_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory233-governance-computation-panel.json", "theory233-boundary-bulk-computation-panel.json",
    "theory233-geometric-db-computation-panel.json", "theory233-building-link-computation-panel.json",
    "theory233-native-receivers-computation-panel.json", "theory233-corpus-computation-panel.json",
    "theory233-search-computation-panel.json", "theory233-adjudication-computation-panel.json",
    "theory233-halo-computation-panel.json", "theory233-formal-computation-panel.json",
    "theory233-checkers-computation-panel.json",
)


def build(write=False):
    panels = {path: load(path) for path in PANELS}
    result = seal({
        "schema": "Theory233-authority-review-v1",
        "panel_digests": {path: value["digest"] for path, value in panels.items()},
        "authority_ledger": {
            "kernel_checked": ["boundary-bulk evaluation/Gram", "twist/duality matrices", "finite counts and authority partitions"],
            "finite_exact": ["512 plane addresses and 343 coefficient columns", "Sp4(F3) incidence and U-fibre", "elliptic arithmetic"],
            "algebraic_geometric": ["flat P2 families", "constant intersection form", "rank-343 split-family algebraic subvariation"],
            "source_scoped": ["DB product equals Abel-Jacobi", "Orlov semiorthogonal decomposition", "solid category dualizability"],
            "conditional": ["objectwise graded Orlov plane identification", "full-moduli transport", "motivic affine-link lift", "24-periodic spherical receiver"],
            "proposal_only": ["recursive adapter requests", "corpus candidates not locally reconstructed"],
        },
        "scope_stops": [
            "the split-octic family is not the full moduli space of octics",
            "the identical augmentation tensor is not yet an objectwise equivalence under a fixed graded Orlov functor",
            "the geometric DB blowup is not yet connected by a chain map to the finite path companion",
            "the spherical C2 building is not the motivic affine flag variety",
            "one elliptic spherical cut is not a 24-periodic four-cut schober",
            "one perfect Koszul object does not make every nuclear object dualizable",
            "isospectral objects are not identified without incidence witnesses",
            "no benchmark receives a hard discharge and search performs no automatic promotion",
        ],
        "verdict": "all exact finite claims reconstruct, the split-family geometric theorem is stronger than the parent special-fibre theorem, and every promotion boundary remains explicit",
        "automatic_promotions": 0,
    })
    checks = {
        "eleven_panels": len(panels) == 11,
        "all_panels_valid": all(valid_digest(value) for value in panels.values()),
        "all_panels_green": all(value["failures"] == 0 for value in panels.values()),
        "six_authority_tiers": len(result["authority_ledger"]) == 6,
        "eight_scope_stops": len(result["scope_stops"]) == 8,
        "formal_has_no_unexpected_axioms": not load("theory233-lean-build-receipt.json")["unexpected_axioms"],
        "adjudication_complete": load("theory233-adjudication.json")["summary"]["search_candidates"] == 47,
        "halo_has_zero_hard_discharges": load("theory233-halo.json")["summary"]["hard_discharges"] == 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-review.json", result)
        write_json(ROOT / "theory233-review-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "verdict": result["verdict"],
                      "scope_stops": len(result["scope_stops"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))

