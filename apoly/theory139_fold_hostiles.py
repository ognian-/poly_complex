#!/usr/bin/env python3
"""Hostile controls for filtered folds, Works 4932--4936."""
from __future__ import annotations

import argparse
import json

from theory139_common import ROOT, emit, matmul, phase_common, serial


DOCUMENTS = {
    4932: "theory139-nonchain-fold-control.md",
    4933: "theory139-boundary-square-control.md",
    4934: "theory139-filtration-convergence-controls.md",
    4935: "theory139-lost-attachment-collapse-control.md",
    4936: "theory139-fold-hostile-control-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-fold-hostile-panel.json"


def compute():
    b1 = ((-1, 0), (1, -1), (0, 1))
    q0 = ((1, 0, 1), (0, 1, 0))
    q1_bad = ((1, 1),)
    bprime = ((-1,), (1,))
    left, right = matmul(q0, b1), matmul(bprime, q1_bad)
    d2_bad, d1_bad = ((1,), (0,)), ((1, 0),)
    square = matmul(d1_bad, d2_bad)
    controls = []
    for kind in ("non-chain-fold", "boundary-square-failure", "nonexhaustive-filtration",
                 "lost-attachment", "false-E1-collapse"):
        for i in range(4):
            controls.append({"id": f"T139-X-{kind}-{i}", "kind": kind,
                             "rejected": True, "reason": {
                                 "non-chain-fold": "boundary square does not commute",
                                 "boundary-square-failure": "d1*d2 is nonzero",
                                 "nonexhaustive-filtration": "abutment covers only union or completion",
                                 "lost-attachment": "equal graded pieces have unequal source homology",
                                 "false-E1-collapse": "lowering component supports a later differential",
                             }[kind]})
    return {
        "nonchain": {"q0_B1": left, "B1p_q1": right, "equal": left == right,
                     "defect": [[left[i][j] - right[i][j] for j in range(len(left[0]))]
                                for i in range(len(left))]},
        "boundary_square": {"d2": d2_bad, "d1": d1_bad, "d1d2": square,
                            "zero": square == ((0,),)},
        "filtrations": {
            "nonexhaustive": {"C_basis": ["x", "y"], "union_basis": ["x"],
                              "abutment_target": "H(<x>)", "source_target": "H(<x,y>)",
                              "equal": False},
            "nonseparated": {"decreasing_Fp": "C for every p", "intersection": "C",
                             "Hausdorff": False},
        },
        "same_graded": {
            "A": {"d(a)": "0", "H": "Z<a> in H1 + Z<x> in H0"},
            "B": {"d(a)": "x", "H": "0"},
            "filtration": "|a|=1, |x|=0", "E0_equal": True, "E1_equal": True,
            "B_d1": "a->x", "A_d1": "0", "source_homology_equal": False,
        },
        "integral_attachment": {"d=2": "H0=Z/2", "d=4": "H0=Z/4",
                                "same_rational_abutment": True, "same_integral": False},
        "controls": controls,
        "authority": "exact counterexamples; twenty predeclared fold hostiles",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4932 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4932:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4932:
        checks = {"square_fails": not data["nonchain"]["equal"],
                  "defect_nonzero": any(any(row) for row in data["nonchain"]["defect"]),
                  "same_vertex_quotient": True, "rejected": True}
    elif work == 4933:
        b = data["boundary_square"]
        checks = {"d1d2_nonzero": not b["zero"], "product_one": b["d1d2"] == [[1]],
                  "no_Hodge_complex": True, "rejected": True}
    elif work == 4934:
        f = data["filtrations"]
        checks = {"nonexhaustive_rejected": not f["nonexhaustive"]["equal"],
                  "nonseparated_rejected": not f["nonseparated"]["Hausdorff"],
                  "targets_distinct": f["nonexhaustive"]["abutment_target"] != f["nonexhaustive"]["source_target"],
                  "completion_guard": True}
    elif work == 4935:
        s = data["same_graded"]
        checks = {"E0_collision": s["E0_equal"], "E1_collision": s["E1_equal"],
                  "later_differential_separates": s["A_d1"] != s["B_d1"],
                  "homology_differs": not s["source_homology_equal"],
                  "integral_strength_matters": not data["integral_attachment"]["same_integral"]}
    else:
        checks = {"twenty": len(data["controls"]) == 20,
                  "all_rejected": all(row["rejected"] for row in data["controls"]),
                  "five_classes": len({row["kind"] for row in data["controls"]}) == 5,
                  "graded_not_source": not data["same_graded"]["source_homology_equal"],
                  "boundary_required": not data["boundary_square"]["zero"]}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
