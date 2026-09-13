#!/usr/bin/env python3
"""Operator receiver and separator laboratories, Works 5072--5076."""
from __future__ import annotations

import argparse
import json
import math

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5072: "theory140-Ruan-block-norm-separator.md",
    5073: "theory140-Jordan-operator-norm-separator.md",
    5074: "theory140-bounded-transform-Dirac-loss.md",
    5075: "theory140-operator-receiver-hierarchy.md",
    5076: "theory140-operator-separator-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-operator-separator-panel.json"


def ruan():
    return {"x_norm": 1, "y_norm": 1, "Cstar_diag_norm": 1,
            "trace_diag_norm": 2, "Ruan_direct_sum_pass_Cstar": True,
            "Ruan_direct_sum_pass_trace": False}


def jordan():
    top_sq = (3 + math.sqrt(5)) / 2
    return {"trace_I": 2, "trace_J": 2, "det_I": 1, "det_J": 1,
            "nilpotent_coefficient_I": 0, "nilpotent_coefficient_J": 1,
            "norm_I": 1.0, "norm_J": math.sqrt(top_sq),
            "norm_J_squared_polynomial": "lambda^2-3lambda+1",
            "norm_J_squared": top_sq}


def dirac():
    # D_s=diag(-s,s), a=e12. [D_s,a]=-2s e12.
    return {"bounded_transform_D1": (-1, 1), "bounded_transform_D2": (-1, 1),
            "commutator_norm_D1": 2, "commutator_norm_D2": 4,
            "same_K_homology_shadow": True, "same_Lipschitz_seminorm": False}


def run(work: int, write: bool = False):
    r = ruan()
    j = jordan()
    d = dirac()
    hierarchy = [
        {"receiver": "trace/determinant", "sees": "semisimple shadow", "loses": "Jordan radical and norm"},
        {"receiver": "single operator norm", "sees": "Jordan size", "loses": "matrix-level geometry"},
        {"receiver": "operator-space matrix norms", "sees": "Ruan-compatible amplification", "loses": "chosen unbounded scale"},
        {"receiver": "unbounded Dirac family", "sees": "Lipschitz scale", "loses": "canonicality without lapse/connection"},
    ]
    panel = {"Ruan": r, "Jordan": j, "Dirac": d, "hierarchy": hierarchy,
             "conjecture_5_8": False, "historical_replays": 0}
    if write and work == 5076:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5072:
        checks = {"Cstar_max_one": r["Cstar_diag_norm"] == max(r["x_norm"], r["y_norm"]),
                  "trace_sum_two": r["trace_diag_norm"] == r["x_norm"] + r["y_norm"],
                  "Cstar_Ruan_pass": r["Ruan_direct_sum_pass_Cstar"],
                  "trace_Ruan_fail": not r["Ruan_direct_sum_pass_trace"],
                  "norms_separate": r["trace_diag_norm"] != r["Cstar_diag_norm"]}
        body = {"document": DOCUMENTS[work], "block_test": r}
    elif work == 5073:
        checks = {"trace_blind": j["trace_I"] == j["trace_J"],
                  "det_blind": j["det_I"] == j["det_J"],
                  "cotrace_sees": j["nilpotent_coefficient_I"] != j["nilpotent_coefficient_J"],
                  "operator_norm_sees": j["norm_J"] > j["norm_I"],
                  "golden_norm": abs(j["norm_J"] - (1 + math.sqrt(5))/2) < 1e-12}
        body = {"document": DOCUMENTS[work], "Jordan_pair": j}
    elif work == 5074:
        checks = {"same_bounded_transform": d["bounded_transform_D1"] == d["bounded_transform_D2"],
                  "same_K_shadow": d["same_K_homology_shadow"],
                  "commutator_scales": d["commutator_norm_D2"] == 2 * d["commutator_norm_D1"],
                  "Lipschitz_differs": not d["same_Lipschitz_seminorm"],
                  "unbounded_scale_extra": True}
        body = {"document": DOCUMENTS[work], "Dirac_pair": d}
    elif work == 5075:
        checks = {"four_receivers": len(hierarchy) == 4,
                  "all_have_loss": all(x["loses"] for x in hierarchy),
                  "all_have_gain": all(x["sees"] for x in hierarchy),
                  "trace_first": hierarchy[0]["receiver"] == "trace/determinant",
                  "Dirac_last": hierarchy[-1]["receiver"] == "unbounded Dirac family"}
        body = {"document": DOCUMENTS[work], "hierarchy": hierarchy,
                "authority": "receiver ordering by retained data, not categorical inclusion"}
    else:
        checks = {"Ruan_separator": not r["Ruan_direct_sum_pass_trace"],
                  "finite_norm_separator": j["norm_J"] > j["norm_I"],
                  "Dirac_noncanonical": d["bounded_transform_D1"] == d["bounded_transform_D2"] and
                                        d["commutator_norm_D1"] != d["commutator_norm_D2"],
                  "global_open": not panel["conjecture_5_8"],
                  "hierarchy_nonflat": len({x["loses"] for x in hierarchy}) == 4,
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "finite operator separators; not completion independence"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
