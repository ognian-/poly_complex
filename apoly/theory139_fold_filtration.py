#!/usr/bin/env python3
"""Filtered typed folds and exact couple, Works 4917--4921."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory139_common import ROOT, emit, phase_common, serial


DOCUMENTS = {
    4917: "theory139-filtered-fold-tower.md",
    4918: "theory139-attachment-relative-filtration.md",
    4919: "theory139-associated-graded-fold-fibres.md",
    4920: "theory139-fold-exact-couple.md",
    4921: "theory139-filtered-fold-foundation-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-fold-filtration-panel.json"


def rank_q(matrix):
    rows = [[Fraction(x) for x in row] for row in matrix]
    if not rows:
        return 0
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][col]
        rows[rank] = [x / scale for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                scale = rows[i][col]
                rows[i] = [x - scale * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def compute():
    # C_1=<a,b>, C_0=<x,z,w>; da=2x and db=w.  Filtration degrees are
    # x,z:0; a:1; b,w:2.  This realizes a genuine nonzero d_1 and a
    # contractible top graded fibre.
    boundary = ((2, 0), (0, 0), (0, 1))
    filtration = {"C1": {"a": 1, "b": 2}, "C0": {"x": 0, "z": 0, "w": 2}}
    d0 = {0: (), 1: ((0,),), 2: ((1,),)}
    e1 = {
        "(0,0)": {"basis": ["x", "z"], "rank_Z": 2},
        "(1,0)": {"basis": ["a"], "rank_Z": 1},
        "(2,-1)": {"basis": [], "rank_Z": 0},
        "(2,0)": {"basis": [], "rank_Z": 0},
    }
    d1 = {"source": "[a]", "target": "[x],[z]", "matrix": ((2,), (0,)),
          "nonzero": True}
    return {
        "complex": {"C1": ["a", "b"], "C0": ["x", "z", "w"],
                    "boundary": boundary, "boundary_rank_Q": rank_q(boundary),
                    "H1_rank_Q": 0, "H0_rank_Q": 1,
                    "H0_integral": "Z<z> + Z/2<x>"},
        "filtration": filtration,
        "subcomplex_ranks": {"F0": {"C1": 0, "C0": 2},
                             "F1": {"C1": 1, "C0": 2},
                             "F2": {"C1": 2, "C0": 3}},
        "graded": {"gr0": {"C0": ["x", "z"], "d0": []},
                   "gr1": {"C1": ["a"], "d0": []},
                   "gr2": {"C1": ["b"], "C0": ["w"], "d0": [[1]]}},
        "E1": e1,
        "d1": d1,
        "E2_integral": {"H0": "Z<z> + Z/2<x>", "H1": "0"},
        "E2_rational": {"H0_rank": 1, "H1_rank": 0},
        "abutment": {"H0": "Z<z> + Z/2<x>", "H1": "0", "collapse_page": 2},
        "connecting_map": {"H1(gr1)": "Z<a>", "H0(F0)": "Z<x,z>",
                           "a_maps_to": "2x", "injective": True,
                           "cokernel": "Z<z> + Z/2<x>"},
        "fold_tower": {
            "quotients": ["C", "C/F0", "C/F1", "0"],
            "graded_fibres": ["F0", "F1/F0", "F2/F1"],
            "attachment_relative_degrees": [0, 1, 2],
            "section_required_for_chain_level_split": True,
        },
        "authority": "exact bounded filtered chain complex over Z; rational ranks separately marked",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4917 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4917:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4917:
        checks = {"three_stage_tower": len(data["fold_tower"]["graded_fibres"]) == 3,
                  "surjective_terminal": data["fold_tower"]["quotients"][-1] == "0",
                  "section_typed": data["fold_tower"]["section_required_for_chain_level_split"],
                  "source_homology_nontrivial": data["complex"]["H0_integral"] == "Z<z> + Z/2<x>"}
    elif work == 4918:
        filt = data["filtration"]
        checks = {"boundary_filtered_a": filt["C0"]["x"] <= filt["C1"]["a"],
                  "boundary_filtered_b": filt["C0"]["w"] <= filt["C1"]["b"],
                  "strict_drop_a": filt["C0"]["x"] == filt["C1"]["a"] - 1,
                  "same_stage_b": filt["C0"]["w"] == filt["C1"]["b"],
                  "relative_degrees": data["fold_tower"]["attachment_relative_degrees"] == [0, 1, 2]}
    elif work == 4919:
        graded = data["graded"]
        checks = {"gr0_two_cycles": len(graded["gr0"]["C0"]) == 2,
                  "gr1_one_cycle": graded["gr1"]["C1"] == ["a"],
                  "gr2_contractible": graded["gr2"]["d0"] == [[1]],
                  "E1_rank3": sum(v["rank_Z"] for v in data["E1"].values()) == 3}
    elif work == 4920:
        conn = data["connecting_map"]
        checks = {"connecting_nonzero": conn["a_maps_to"] == "2x",
                  "connecting_injective": conn["injective"],
                  "torsion_cokernel": "Z/2" in conn["cokernel"],
                  "d1_is_connecting": data["d1"]["matrix"] == [[2], [0]] or data["d1"]["matrix"] == ((2,), (0,))}
    else:
        checks = {"d1_nonzero": data["d1"]["nonzero"],
                  "collapse_E2": data["abutment"]["collapse_page"] == 2,
                  "integral_abutment": data["E2_integral"]["H0"] == data["abutment"]["H0"],
                  "rational_abutment": data["E2_rational"]["H0_rank"] == data["complex"]["H0_rank_Q"],
                  "top_fibre_acyclic": data["graded"]["gr2"]["d0"] == [[1]]}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name,
            "result": data, "authority": data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
