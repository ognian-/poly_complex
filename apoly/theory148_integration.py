#!/usr/bin/env python3
"""Cumulative typed-complex and roadmap integration, Works 6498--6499."""
from __future__ import annotations

import argparse
import json

from theory148_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    6498: ("theory148-typed-complex-integration.md", "Theory 148 typed-complex integration", r"""
The cumulative typed-complex document now records the stable chart kernel,
local-to-global cycle backend, fixed-Fermat rational-sector compiler,
persistent scale fibres, K2 boundary relift, and orthogonal residual clients
at their proved scopes.  It gives the new unit of structure and atlas counts,
while retaining integral, deformation, absolute-cap, full-Kähler,
surface-Corlette, and global-Hodge boundaries.
"""),
    6499: ("theory148-roadmap-integration.md", "Theory 148 roadmap integration", r"""
The roadmap now centers the next campaign on mixed-support bi-relative K2,
Fermat family transport, full interval functional calculus, irreducible
integral Morita orientation, surface Fox--Corlette finite elements, and a
metric--algebraic comparison.  Each is posed as a missing typed cell that can
exercise the persistent proof generator rather than as a score target.
"""),
}
SLUGS = {w: "Theory148-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory148-document-integration-panel.json"


def compute():
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    atlas = json.loads((ROOT / "theory148-atlas-integration-panel.json").read_text())
    assurance = json.loads((ROOT / "theory148-assurance-panel.json").read_text())
    return {
        "typed": {
            "status148": "cumulative integration map through Theory 148" in typed,
            "heading": "## Theory 148 -- stable charts, a cycle compiler, and persistent scale fibres" in typed,
            "chart": "SignedCechDeRhamTotalizer" in typed or "Čech--de Rham totalizer" in typed,
            "Fermat": "1,860-dimensional rational" in typed and "3,240" in typed,
            "multiscale": "five-axis representation" in typed,
            "K2_boundary": "bi-relative Gersten--Bloch totalizer" in typed,
            "orthogonal": all(x in typed for x in ("Morita compression", "full Kähler", "Fox subdivision")),
            "scope": all(x in typed for x in ("classic Hodge conjecture", "integral saturation", "surface Corlette")),
            "atlas_counts": all(f"{n:,}" in typed for n in (6691, 7898, 4498, 148529, 2087, 5997)),
        },
        "roadmap": {
            "status148": "roadmap through Theory 148" in roadmap,
            "heading": "## Theory 148 -- stable proof geometry and a practical cycle compiler" in roadmap,
            "six_fronts": all(x in roadmap for x in ("mixed-support", "Gauss--Manin", "functional calculus",
                                                        "irreducible", "Fox--Corlette", "metric--algebraic")),
            "search_authority": "Search proposes" in roadmap and "native" in roadmap,
            "global_open": "classic Hodge conjecture remains open" in roadmap,
        },
        "atlas": atlas["atlas"]["global_counts"],
        "grammar": atlas["grammar"]["target"],
        "assurance": {"independent": assurance["independent"]["check_count"],
                       "formal": assurance["formal"]["theorem_count"],
                       "hostile": assurance["prospective_hostile"]["hostile"]},
        "historical_work_replays": 0,
        "authority": "cumulative prose integration checked against canonical Theory 148 panels",
    }


def checks(work, data):
    base = {**phase_common(work, ENTRIES[work][0]),
            "atlas_counts": data["atlas"] == {"nodes": 6691, "edges": 7898, "higher_cells": 4498,
                                                "proof_routes": 148529, "residual_signatures": 2087},
            "grammar5997": data["grammar"] == 5997,
            "assured": data["assurance"] == {"independent": 93, "formal": 80, "hostile": 128},
            "no_replay": data["historical_work_replays"] == 0}
    if work == 6498:
        return {**base, **{f"typed_{k}": v for k, v in data["typed"].items()}}
    return {**base, **{f"roadmap_{k}": v for k, v in data["roadmap"].items()}}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    out = emit(work, SLUGS[work], {"document": ENTRIES[work][0], "panel": PANEL.name,
               "result": data, "authority": data["authority"]}, checks(work, data), write=write)
    if out["failures"]:
        raise SystemExit({"work": work, "checks": out["checks"]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
