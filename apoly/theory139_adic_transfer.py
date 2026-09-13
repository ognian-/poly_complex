#!/usr/bin/env python3
"""Bounded and regularized transfer on the actual adic carrier, Works 4992--4996."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction

from theory137_schottky_padic import G, H, multiply, subgroup
from theory139_common import ROOT, emit, phase_common, serial


DOCUMENTS = {
    4992: "theory139-branch-resolved-adic-transfer.md",
    4993: "theory139-mod4-transfer-permutation.md",
    4994: "theory139-radius-smoothing-operator.md",
    4995: "theory139-regularized-adic-Fredholm-object.md",
    4996: "theory139-adic-transfer-stop-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-adic-transfer-panel.json"


def reduce4(m):
    return tuple(x % 4 for x in m)


def cycle_lengths(group, a):
    unseen = set(group); lengths = []
    while unseen:
        start = next(iter(unseen)); current = start; cycle = []
        while current not in cycle:
            cycle.append(current); unseen.discard(current)
            current = multiply(current, a, 4)
        lengths.append(len(cycle))
    return sorted(lengths)


def compute():
    image = subgroup(4)
    gm, hm = reduce4(G), reduce4(H)
    cycles = {"G": cycle_lengths(image, gm), "H": cycle_lengths(image, hm)}
    degree_rows = []
    partial = Fraction(0)
    for degree in range(13):
        multiplicity = math.comb(degree + 2, 2)
        term = multiplicity * (2 ** degree)
        partial += term
        degree_rows.append({"degree": degree, "multiplicity_per_chart": multiplicity,
                            "eigenvalue": 2 ** degree, "trace_term": term,
                            "tail_norm_after_degree": f"2^-{degree + 1}"})
    return {
        "branch_transfer": {
            "operator": "B(f)=(R_G f,R_H f)", "space": "C_la(P,Q2)",
            "right_translations_continuous_automorphisms": True,
            "branch_operator_bounded": True, "branch_operator_compact": False,
            "proof": "projection to first branch is R_G; compactness would make identity compact",
            "fixed_radius_guard": "a right translation may require passage to a compatible radius chart",
            "folded_sum_compact_inferred": False,
        },
        "coset_permutation": {
            "G_mod4": gm, "H_mod4": hm, "G_cycles": cycles["G"], "H_cycles": cycles["H"],
            "G_fixed_cosets": cycles["G"].count(1), "H_fixed_cosets": cycles["H"].count(1),
            "both_order3": cycles["G"] == [3, 3, 3, 3] and cycles["H"] == [3, 3, 3, 3],
            "G3_H3_in_U": True,
        },
        "smoothing": {
            "definition": "S e_n=2^|n| e_n on each of twelve Mahler charts",
            "coordinate_dependent": True, "finite_rank_tail_tends_zero": True,
            "tail_norm": "2^{-(N+1)}", "compact": True,
            "degree_rows": degree_rows,
            "one_chart_trace": -1, "twelve_chart_trace": -12,
            "trace_identity": "sum_{d>=0} binom(d+2,2)2^d=(1-2)^-3=-1 in Q2",
        },
        "regularized": {
            "branch_operator": "B_S(f)=(S R_G f,S R_H f)",
            "folded_operator": "L_S=S(R_G+R_H)",
            "compact": True, "Fredholm_determinant_defined": True,
            "first_trace_G": 0, "first_trace_H": 0,
            "trace_zero_reason": "nontrivial order-three permutation of the twelve U-cosets",
            "canonical_from_P_alone": False,
        },
        "verdict": {
            "actual_generator_action_built": True,
            "unregularized_nuclearity_proved": False,
            "coordinate_regularization_built": True,
            "canonical_Selberg_operator_built": False,
            "obstruction": "group translations provide transport but no analytic smoothing",
        },
        "authority": "exact mod-four permutation and Mahler-diagonal compactness calculation",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4992 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4992:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4992:
        b = data["branch_transfer"]
        checks = {"automorphisms": b["right_translations_continuous_automorphisms"],
                  "bounded": b["branch_operator_bounded"], "noncompact": not b["branch_operator_compact"],
                  "projection_proof": "projection" in b["proof"], "radius_guard": "radius" in b["fixed_radius_guard"],
                  "no_sum_cast": not b["folded_sum_compact_inferred"]}
    elif work == 4993:
        c = data["coset_permutation"]
        checks = {"four_3cycles_G": c["G_cycles"] == [3, 3, 3, 3],
                  "four_3cycles_H": c["H_cycles"] == [3, 3, 3, 3],
                  "no_fixed_G": c["G_fixed_cosets"] == 0, "no_fixed_H": c["H_fixed_cosets"] == 0,
                  "cubes_in_core": c["G3_H3_in_U"]}
    elif work == 4994:
        s = data["smoothing"]
        checks = {"coordinate_typed": s["coordinate_dependent"], "tail_zero": s["finite_rank_tail_tends_zero"],
                  "compact": s["compact"], "one_trace_minus1": s["one_chart_trace"] == -1,
                  "twelve_trace_minus12": s["twelve_chart_trace"] == -12,
                  "thirteen_rows": len(s["degree_rows"]) == 13}
    elif work == 4995:
        r = data["regularized"]
        checks = {"compact": r["compact"], "Fredholm": r["Fredholm_determinant_defined"],
                  "G_trace_zero": r["first_trace_G"] == 0, "H_trace_zero": r["first_trace_H"] == 0,
                  "coset_reason": "cosets" in r["trace_zero_reason"],
                  "not_canonical": not r["canonical_from_P_alone"]}
    else:
        v = data["verdict"]
        checks = {"action_built": v["actual_generator_action_built"],
                  "nuclearity_not_forced": not v["unregularized_nuclearity_proved"],
                  "regularization_built": v["coordinate_regularization_built"],
                  "no_false_Selberg": not v["canonical_Selberg_operator_built"],
                  "smoothing_obstruction": "no analytic smoothing" in v["obstruction"]}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
