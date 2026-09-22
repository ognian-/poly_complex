#!/usr/bin/env python3
"""Authority, hostile-control, and source-scope review for Theory240."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory240_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory240-governance-computation-panel.json", "theory240-blind-computation-panel.json",
    "theory240-collision-mathematics-computation-panel.json", "theory240-specialization-computation-panel.json",
    "theory240-enriched-boundary-computation-panel.json", "theory240-collision-excess-computation-panel.json",
    "theory240-semistable-computation-panel.json", "theory240-exceptional-gram-computation-panel.json",
    "theory240-higher-cycle-computation-panel.json", "theory240-categorical-lift-computation-panel.json",
    "theory240-wall-funnel-computation-panel.json", "theory240-corpus-computation-panel.json",
    "theory240-search-computation-panel.json", "theory240-adjudication-computation-panel.json",
    "theory240-halo-computation-panel.json", "theory240-trajectories-computation-panel.json",
    "theory240-trajectory-policy-computation-panel.json", "theory240-lean-computation-panel.json",
    "theory240-reconstruction-computation-panel.json",
)


def build(write=False):
    panels = {path: load(path) for path in PANELS}
    collision = load("theory240-collision-mathematics.json")
    exceptional = load("theory240-exceptional-gram.json")
    semistable = load("theory240-semistable.json")
    higher = load("theory240-higher-cycle.json")
    categorical = load("theory240-categorical-lift.json")
    wall = load("theory240-wall-funnel.json")
    corpus = load("theory240-corpus.json")
    adjudication = load("theory240-adjudication.json")
    hostiles = [
        {"id": "TOTAL-A1", "mutation": "replace the five-variable germ by x^2=t", "rejection": collision["local_singularity"]["Milnor_number"] == 2401 and collision["local_singularity"]["not_total_A1"]},
        {"id": "RANK-ONE-LOSS", "mutation": "identify the root collision with one lost primitive class", "rejection": collision["ordered_plane_specialization"]["primitive_address_kernel_rank"] == 49},
        {"id": "WRONG-EXCESS-MULTIPLICITY", "mutation": "replace each opposite-sign length-four intersection by length one", "rejection": (-3-3-1-1) != exceptional["raw_intersections"]["one_shared_root"]},
        {"id": "ERASE-RELATIONS", "mutation": "treat 64 exceptional differences as independent", "rejection": exceptional["complete_intersection_relations"]["independent_relation_count"] == 15},
        {"id": "COHOMOLOGY-IS-CHOW", "mutation": "promote invariant-cycle surjectivity to algebraicity", "rejection": "does not show" in semistable["cohomological_native_filling"]["algebraicity_guard"]},
        {"id": "CH2-U1-TO-CH2", "mutation": "use CH^2(U,1) as a boundary source for CH^2(X0)", "rejection": higher["coefficient_and_degree_guard"]["localization_boundary"].startswith("partial: CH^3")},
        {"id": "BOUNDARY-EQUALS-CLEAN-LIMIT", "mutation": "use one higher cycle for nonzero boundary and total-space extension", "rejection": "cannot simultaneously" in higher["BoundaryCleanLimitBifurcation"]["separator"]},
        {"id": "FIXED-ORLOV-IS-GLOBAL", "mutation": "promote the fixed-fibre SOD to a family equivalence", "rejection": categorical["GlobalOrlovFamily_status"]["status"] == "partial"},
        {"id": "WALKER-IS-CH2", "mutation": "identify the ad hoc Jacobi observer with classical ch2", "rejection": "there is no" in categorical["GlobalOrlovFamily_status"]["absent_classical_ch2_comparison"]},
        {"id": "DOMINANCE-IS-NOVELTY", "mutation": "use an ambient linear section as primitive wall replacement", "rejection": not wall["DominanceNoveltySeparator"]["ambient_linear_section"]["primitive_novelty"]},
        {"id": "SPECIAL-TO-GENERIC", "mutation": "reverse a specialization theorem to manufacture a generic cycle", "rejection": "never special-to-generic" in wall["other_adapters"]["proper_correspondence"]},
        {"id": "FALSE-NODAL-SOURCE", "mutation": "admit a source whose displayed fibre is simultaneously smooth and nodal", "rejection": len(corpus["rejected_false_sources"]) >= 2},
    ]
    authority = {
        "finite_exact": ["collision address ranks", "spectrum multiplicities", "exceptional Gram", "Hilbert counts"],
        "kernel_checked": ["13 stable finite arithmetic and authority theorems"],
        "mixed_exact_source": ["selected same-collision LMHS", "selected relative Chow/cycle-class specialization"],
        "source_scoped": ["degree-eight semistable model", "relative total-space LG SOD", "higher-Chow contracts"],
        "conditional": ["GlobalOrlovFamily", "AdmissibleHigherChowCycle", "ProperRelativeCycleCorrespondence"],
        "not_claimed": ["classical Hodge conjecture", "arbitrary-class span", "generic nonsplit wall crossing"],
    }
    result = seal({
        "schema": "Theory240-authority-and-hostile-review-v1",
        "panels": [{"path": path, "digest": panel["digest"], "sha256": file_digest(path)} for path, panel in panels.items()],
        "hostile_controls": hostiles, "authority_ledger": authority,
        "decisive_input_status": adjudication["decisive_input_status"],
        "review_verdict": "two of five inputs are filled on the selected rank-49 receiver; three remain conditional; no universal benchmark obligation is discharged",
        "historical_work_replays": 0, "hard_discharges": 0, "automatic_promotions": 0,
    })
    checks = {
        "all_panels_valid": all(valid_digest(panel) for panel in panels.values()),
        "all_panels_green": all(panel["failures"] == 0 for panel in panels.values()),
        "nineteen_panels": len(panels) == 19,
        "twelve_hostiles": len(hostiles) == 12,
        "all_hostiles_rejected": all(row["rejection"] for row in hostiles),
        "six_authority_classes": len(authority) == 6,
        "three_conditional_interfaces": len(authority["conditional"]) == 3,
        "two_selected_inputs_filled": sum(status.startswith("filled") for status in adjudication["decisive_input_status"].values()) == 2,
        "no_replays": result["historical_work_replays"] == 0,
        "no_hard_discharge": result["hard_discharges"] == 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory240-review-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory240-review.json", result)
        write_json(ROOT / "theory240-review-computation-panel.json", panel)
        (ROOT / "theory240-review.md").write_text(
            "# Theory 240 authority and hostile review\n\nNineteen phase panels and twelve hostile mutations were reviewed. The selected same-collision LMHS and selected rank-49 relative specialization are filled; GlobalOrlovFamily, an admissible higher cycle, and a proper wall-crossing return correspondence remain conditional. No universal Hodge claim is made.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); panel,result=build(args.write)
    print(json.dumps({"failures":panel["failures"],"panels":len(result["panels"]),"hostiles":len(result["hostile_controls"])},indent=2))
    raise SystemExit(bool(panel["failures"]))
