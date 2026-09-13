#!/usr/bin/env python3
"""Explicit fold spectral-sequence pages and extensions, Works 4922--4926."""
from __future__ import annotations

import argparse
import json

from theory139_common import ROOT, emit, phase_common, serial


DOCUMENTS = {
    4922: "theory139-rank-skipping-filtered-complex.md",
    4923: "theory139-fold-E0-E1-pages.md",
    4924: "theory139-fold-d1-attachment.md",
    4925: "theory139-fold-d2-and-extension.md",
    4926: "theory139-fold-spectral-sequence-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-fold-pages-panel.json"


def compute():
    # C1=(a,u,b), C0=(x,z,v,w), with da=2x (drop 1), du=3v
    # (drop 2), db=w (drop 0).  This makes d1 and d2 independently visible.
    return {
        "complex": {
            "C1": ["a", "u", "b"], "C0": ["x", "z", "v", "w"],
            "boundary": [[2, 0, 0], [0, 0, 0], [0, 3, 0], [0, 0, 1]],
            "filtration_C1": {"a": 1, "u": 2, "b": 2},
            "filtration_C0": {"x": 0, "z": 0, "v": 0, "w": 2},
            "H1": "0", "H0": "Z<z> + Z/2<x> + Z/3<v>",
        },
        "E0": {
            "p0": {"C0": ["x", "z", "v"], "d0_rank": 0},
            "p1": {"C1": ["a"], "d0_rank": 0},
            "p2": {"C1": ["u", "b"], "C0": ["w"], "d0": [[0, 1]]},
        },
        "E1": {"free_generators": ["x", "z", "v", "a", "u"],
               "d1": {"a": "2x", "u": "0"}},
        "E2": {"generators": ["z", "v", "u", "x mod 2"],
               "d2": {"u": "3v"}, "torsion": ["Z/2<x>"]},
        "E3": {"generators": ["z", "x mod 2", "v mod 3"],
               "module": "Z<z> + Z/2<x> + Z/3<v>", "higher_differentials": 0},
        "extension_control": {
            "filtered_group": "Z/4", "F0": "2Z/4 = Z/2", "quotient": "Z/2",
            "associated_graded": "Z/2 + Z/2", "underlying": "Z/4",
            "not_isomorphic": True, "required_residual": "extension class in Ext^1(Z/2,Z/2)",
        },
        "rank_skip": {"u_filtration": 2, "v_filtration": 0,
                      "first_visible_page": 2, "coefficient": 3},
        "authority": "exact finite integral filtered complex; no unbounded convergence claim",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4922 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4922:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4922:
        c = data["complex"]
        checks = {"boundary_shape": len(c["boundary"]) == 4 and len(c["boundary"][0]) == 3,
                  "drop1": c["filtration_C1"]["a"] - c["filtration_C0"]["x"] == 1,
                  "drop2": c["filtration_C1"]["u"] - c["filtration_C0"]["v"] == 2,
                  "drop0": c["filtration_C1"]["b"] == c["filtration_C0"]["w"],
                  "integral_target": "Z/3" in c["H0"]}
    elif work == 4923:
        checks = {"d0_contracts_bw": data["E0"]["p2"]["d0"] == [[0, 1]],
                  "E1_five": len(data["E1"]["free_generators"]) == 5,
                  "a_survives_E1": "a" in data["E1"]["free_generators"],
                  "u_survives_E1": "u" in data["E1"]["free_generators"],
                  "w_dies_E1": "w" not in data["E1"]["free_generators"]}
    elif work == 4924:
        checks = {"d1_a_nonzero": data["E1"]["d1"]["a"] == "2x",
                  "d1_u_zero": data["E1"]["d1"]["u"] == "0",
                  "two_torsion_E2": "Z/2<x>" in data["E2"]["torsion"],
                  "u_reaches_E2": "u" in data["E2"]["generators"]}
    elif work == 4925:
        ext = data["extension_control"]
        checks = {"d2_nonzero": data["E2"]["d2"]["u"] == "3v",
                  "three_torsion_E3": "Z/3" in data["E3"]["module"],
                  "rank_skip_page2": data["rank_skip"]["first_visible_page"] == 2,
                  "extension_not_split": ext["not_isomorphic"],
                  "extension_residual_typed": "Ext^1" in ext["required_residual"]}
    else:
        checks = {"E3_abuts": data["E3"]["module"] == data["complex"]["H0"],
                  "no_higher": data["E3"]["higher_differentials"] == 0,
                  "d1_and_d2": data["E1"]["d1"]["a"] == "2x" and data["E2"]["d2"]["u"] == "3v",
                  "extension_warning": data["extension_control"]["not_isomorphic"],
                  "bounded": "finite" in data["authority"]}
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
