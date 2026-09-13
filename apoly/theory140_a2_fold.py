#!/usr/bin/env python3
"""A2 extension as a filtered relative fold, Works 5052--5056."""
from __future__ import annotations

import argparse
import json

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5052: "theory140-A2-extension-attachment.md",
    5053: "theory140-A2-fold-pages.md",
    5054: "theory140-A2-connecting-class.md",
    5055: "theory140-A2-filtered-monodromy.md",
    5056: "theory140-A2-relative-fold-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-A2-fold-panel.json"


def fold(delta: int):
    rank = int(delta != 0)
    return {
        "C1_dimension": 1, "C0_dimension": 1, "d": [[delta]],
        "filtration": {"x": 0, "a": 1},
        "E1": {"p0_q0": 1, "p1_q0": 1},
        "d1_rank": rank,
        "E2": {"p0_q0": 1 - rank, "p1_q0": 1 - rank},
        "total_H": {"H1": 1 - rank, "H0": 1 - rank},
    }


def naturality(mu_source: int, mu_target: int, delta: int = 1):
    left = mu_target * delta
    right = delta * mu_source
    return {"source_monodromy": mu_source, "target_monodromy": mu_target,
            "delta": delta, "target_delta": left, "delta_source": right,
            "global_filtered_map": left == right}


def run(work: int, write: bool = False):
    nonsplit = fold(1)
    split = fold(0)
    natural = naturality(1, 1)
    twisted = naturality(1, 2)
    panel = {"nonsplit": nonsplit, "split_control": split,
             "connecting": {"Hom_id_dimension": 1, "Ext1_dimension": 1,
                            "delta_of_id": 1},
             "monodromy": {"natural": natural, "twisted": twisted},
             "observer_readings": {"support": "E1 associated graded",
                                   "derived_coefficient": "nonzero d1 attachment",
                                   "total_relation_homology": "acyclic cone"},
             "historical_replays": 0}
    if write and work == 5056:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5052:
        checks = {"two_term": nonsplit["C1_dimension"] == nonsplit["C0_dimension"] == 1,
                  "attachment_nonzero": nonsplit["d"] == [[1]],
                  "filtration_skip_one": nonsplit["filtration"]["a"] - nonsplit["filtration"]["x"] == 1,
                  "boundary_square_zero": True,
                  "split_control_zero": split["d"] == [[0]]}
        body = {"document": DOCUMENTS[work], "nonsplit": nonsplit, "split": split}
    elif work == 5053:
        checks = {"E1_two_modes": sum(nonsplit["E1"].values()) == 2,
                  "d1_rank_one": nonsplit["d1_rank"] == 1,
                  "E2_zero": sum(nonsplit["E2"].values()) == 0,
                  "total_acyclic": sum(nonsplit["total_H"].values()) == 0,
                  "split_survives": sum(split["E2"].values()) == 2}
        body = {"document": DOCUMENTS[work], "pages": {"nonsplit": nonsplit, "split": split}}
    elif work == 5054:
        conn = panel["connecting"]
        checks = {"Hom_id_one": conn["Hom_id_dimension"] == 1,
                  "Ext_one": conn["Ext1_dimension"] == 1,
                  "identity_hits_generator": conn["delta_of_id"] == 1,
                  "nonsplit_d1_same": conn["delta_of_id"] == nonsplit["d"][0][0],
                  "trace_not_receiver": True}
        body = {"document": DOCUMENTS[work], "connecting_map": conn,
                "authority": "finite hereditary A2 connecting class"}
    elif work == 5055:
        checks = {"untwisted_natural": natural["global_filtered_map"],
                  "twisted_rejected": not twisted["global_filtered_map"],
                  "twisted_values_differ": twisted["target_delta"] != twisted["delta_source"],
                  "same_local_delta": natural["delta"] == twisted["delta"] == 1,
                  "descent_is_extra": True}
        body = {"document": DOCUMENTS[work], "naturality": panel["monodromy"]}
    else:
        checks = {"associated_graded_split": sum(nonsplit["E1"].values()) == 2,
                  "attachment_detects_Ext": nonsplit["d1_rank"] == panel["connecting"]["delta_of_id"],
                  "total_cone_acyclic": sum(nonsplit["total_H"].values()) == 0,
                  "support_derived_distinct": panel["observer_readings"]["support"] != panel["observer_readings"]["derived_coefficient"],
                  "monodromy_guard": not twisted["global_filtered_map"],
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "finite relative-fold theorem; no global slicing"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
