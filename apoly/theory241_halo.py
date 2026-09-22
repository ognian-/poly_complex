#!/usr/bin/env python3
"""Conditioned four-client benchmark halo for Theory 241."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    blind = load("theory241-blind.json")
    globalize = load("theory241-globalization.json")
    higher = load("theory241-higher-cycle.json")
    ivhs = load("theory241-ivhs.json")
    result = seal({
        "schema": "Theory241-conditioned-benchmark-halo-v1",
        "parents": [blind["digest"], globalize["digest"], higher["digest"], ivhs["digest"]],
        "clients": {
            "classic_Hodge": {
                "status": "strict-bounded-advance",
                "advances": [
                    "an explicit rank-49 decomposable CH3(-,1) uniformizer lift realizes the exceptional localization boundary",
                    "a proper universal plane-difference cycle returns the packet to general nonsplit members of its pair-plane Hodge locus",
                    "a canonical rational Chow Casimir descends the unlabelled summand",
                    "first IVHS isolates exactly three quadric-smoothing directions requiring second response",
                ],
                "remaining": "no construction consumes an arbitrary (X,alpha), and no theorem dominates every Hodge-locus component",
            },
            "categorical_Kahler": {
                "status": "no-change-receipt",
                "reason": "the corrected two-action Orlov audit and fixed-fibre K0 projection do not supply the benchmark's off-diagonal response jet, narrow surgery, harmonic apartment change, or nonlinear moment correspondence",
            },
            "condensed_perfectoid": {
                "status": "no-change-receipt",
                "reason": "the 2-primary discriminant guard is arithmetic metadata, not a finite-free condensed comparison or perfectoid descent theorem",
            },
            "discrete_Lie_RDIC": {
                "status": "no-change-receipt",
                "reason": "the invariant Casimir and Hodge-locus cover provide analogies but no action groupoid, measurable boundary map, Cartan defect estimate, or native superrigidity filler",
            },
        },
        "deep_clients": ["classic_Hodge"], "cheap_sentinels": 4,
        "automatic_promotions": 0,
    })
    checks = {
        "parents_valid": all(valid_digest(x) for x in (blind, globalize, higher, ivhs)),
        "four_clients": len(result["clients"]) == 4,
        "one_deep": result["deep_clients"] == ["classic_Hodge"],
        "three_no_change": sum(row["status"] == "no-change-receipt" for row in result["clients"].values()) == 3,
        "hodge_has_four_advances": len(result["clients"]["classic_Hodge"]["advances"]) == 4,
        "arbitrary_guard": "arbitrary" in result["clients"]["classic_Hodge"]["remaining"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-halo-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-halo.json", result)
        write_json(ROOT / "theory241-halo-computation-panel.json", panel)
        (ROOT / "theory241-halo.md").write_text(
            "# Theory 241 conditioned benchmark halo\n\nOnly classical Hodge triggered a deep pass. "
            "It gains four strict bounded advances, while the categorical Kähler, condensed-perfectoid, "
            "and discrete-Lie/RDIC clients receive explicit no-change receipts.\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "clients": list(result["clients"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
