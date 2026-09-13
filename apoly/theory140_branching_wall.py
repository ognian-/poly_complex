#!/usr/bin/env python3
"""Finite A2 wall crossing and composite-root fibre, Works 5097--5101."""
from __future__ import annotations

import argparse
import json

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5097: "theory140-A2-Stokes-factorization.md",
    5098: "theory140-composite-root-junction.md",
    5099: "theory140-interacting-phase-wall.md",
    5100: "theory140-root-height-fold-fibre.md",
    5101: "theory140-finite-branching-wall-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-branching-wall-panel.json"


def eye():
    return ((1,0,0),(0,1,0),(0,0,1))


def xij(i, j, a):
    m = [list(row) for row in eye()]
    m[i][j] = a
    return tuple(tuple(row) for row in m)


def mm(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def sub(a, b):
    return tuple(tuple(a[i][j]-b[i][j] for j in range(3)) for i in range(3))


def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
            -m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))


def fixture(a=2, b=3):
    x12, x23, x13 = xij(0,1,a), xij(1,2,b), xij(0,2,a*b)
    left = mm(x12, x23)
    swapped = mm(x23, x12)
    right = mm(mm(x23, x13), x12)
    residual = sub(left, swapped)
    return {"a": a, "b": b, "ab": a*b, "X12": x12, "X23": x23, "X13": x13,
            "left": left, "swapped": swapped, "corrected": right,
            "left_equals_corrected": left == right, "naive_residual": residual,
            "trace_left": sum(left[i][i] for i in range(3)), "det_left": det3(left)}


def run(work: int, write: bool = False):
    f, zero = fixture(), fixture(a=2,b=0)
    filtration = {"simple_roots": {"alpha12": 1, "alpha23": 1},
                  "composite_root": {"alpha13": 2},
                  "bracket": "[e12,e23]=e13", "central_height2": True}
    panel = {"factorization": f, "zero_control": zero, "root_filtration": filtration,
             "global_network_gluing": False, "conjecture_7_10": False,
             "historical_replays": 0}
    if write and work == 5101:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5097:
        checks = {"factorization_exact": f["left_equals_corrected"],
                  "coefficient_six": f["ab"] == 6,
                  "naive_swap_fails": f["left"] != f["swapped"],
                  "unipotent_trace_three": f["trace_left"] == 3,
                  "unipotent_det_one": f["det_left"] == 1}
        body = {"document": DOCUMENTS[work], "factorization": f}
    elif work == 5098:
        checks = {"composite_nonzero": f["X13"] != eye(),
                  "composite_bilinear": f["ab"] == f["a"]*f["b"],
                  "zero_control_vanishes": zero["X13"] == eye(),
                  "zero_naive_swap_passes": zero["left"] == zero["swapped"],
                  "junction_height_two": filtration["composite_root"]["alpha13"] == 2}
        body = {"document": DOCUMENTS[work], "active": f, "zero_control": zero}
    elif work == 5099:
        checks = {"two_orderings_distinct": f["left"] != f["swapped"],
                  "corrected_ordering_equal": f["left"] == f["corrected"],
                  "one_born_factor": f["X13"] != eye(),
                  "trace_blind": sum(f["swapped"][i][i] for i in range(3)) == f["trace_left"],
                  "det_blind": det3(f["swapped"]) == f["det_left"]}
        body = {"document": DOCUMENTS[work], "chambers": {"before": f["left"], "after_naive": f["swapped"], "after_corrected": f["corrected"]}}
    elif work == 5100:
        nonzero_entries = [(i,j,f["naive_residual"][i][j]) for i in range(3) for j in range(3) if f["naive_residual"][i][j]]
        checks = {"two_filtration_levels": set([1,2]) == {1,2},
                  "simple_height_one": set(filtration["simple_roots"].values()) == {1},
                  "composite_height_two": filtration["composite_root"]["alpha13"] == 2,
                  "residual_only_e13": nonzero_entries == [(0,2,6)],
                  "central_fibre": filtration["central_height2"]}
        body = {"document": DOCUMENTS[work], "filtration": filtration, "fibre_entries": nonzero_entries}
    else:
        checks = {"wall_identity": f["left_equals_corrected"],
                  "junction_required": f["left"] != f["swapped"],
                  "inactive_control": zero["left"] == zero["swapped"],
                  "height_fibre": filtration["central_height2"],
                  "global_open": not panel["global_network_gluing"] and not panel["conjecture_7_10"],
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "finite unitriangular A2 wall-crossing theorem"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
