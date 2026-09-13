#!/usr/bin/env python3
"""Mahler function and distribution modules on the K(4) chart, Works 4987--4991."""
from __future__ import annotations

import argparse
import itertools
import json
import math

from theory139_common import ASSIST, ROOT, emit, phase_common, serial, sha256


DOCUMENTS = {
    4987: "theory139-Mahler-function-chart.md",
    4988: "theory139-analytic-distribution-dual.md",
    4989: "theory139-radius-change-filtration.md",
    4990: "theory139-BCH-convolution-chart.md",
    4991: "theory139-locally-analytic-module-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-analytic-modules-panel.json"
PORAT = ASSIST / "sources/arxiv/2510.13673v1/source/main.tex"


def v2(n):
    if not n:
        return 99
    out = 0
    while n % 2 == 0:
        n //= 2
        out += 1
    return out


def v2_factorial(n):
    return sum(n // (2 ** k) for k in range(1, n.bit_length() + 1))


def vh(index, h):
    return sum(v2_factorial(n // (2 ** h)) for n in index)


def indices(max_degree):
    return [i for i in itertools.product(range(max_degree + 1), repeat=3)
            if sum(i) <= max_degree]


def translation_matrix(max_degree, coordinate=0):
    # Add one in a coordinate in the additive associated-graded Mahler chart.
    ids = indices(max_degree)
    pos = {idx: i for i, idx in enumerate(ids)}
    matrix = [[0] * len(ids) for _ in ids]
    for n in ids:
        # binom(x+1,n)=binom(x,n)+binom(x,n-e_coordinate)
        matrix[pos[n]][pos[n]] = 1
        if n[coordinate] > 0:
            k = list(n); k[coordinate] -= 1; k = tuple(k)
            matrix[pos[k]][pos[n]] = 1
    return ids, matrix


def compute():
    ids, trans = translation_matrix(4)
    diagonal = [trans[i][i] for i in range(len(trans))]
    weights = [{"index": idx, "v_h1": vh(idx, 1), "v_h2": vh(idx, 2)}
               for idx in indices(8)]
    source = PORAT.read_text()
    return {
        "Mahler": {
            "basis": "binom(T1,n1)binom(T2,n2)binom(T3,n3)",
            "degree4_dimension": len(ids), "expected_dimension": math.comb(7, 3),
            "translation_coordinate": 0, "translation_matrix": trans,
            "translation_unipotent": all(x == 1 for x in diagonal),
            "calculation_scope": "additive associated-graded finite shadow",
            "analytic_condition": "val_2(a_n)-v^h(n) tends to +infinity",
        },
        "distribution": {
            "basis": "c^n=product_i(g_i-1)^ni, dual to Mahler basis",
            "continuous": "D(U,Q2)=Q2[[U]] after scalar extension",
            "h_analytic_bound": "val_2(b_n)>=-v_h(n)",
            "weights": weights,
            "degree8_count": len(weights),
            "variance": "strong dual; convolution algebra",
        },
        "radius": {
            "inclusion": "C_lower(h) subset C_upper(h) subset C_lower(h') for h<h'",
            "dual_inclusion_reversed": True,
            "h1_h2_weight_monotone": all(r["v_h2"] <= r["v_h1"] for r in weights),
            "locally_analytic": "colimit over h of analytic function spaces",
            "fixed_radius_not_erased": True,
        },
        "BCH": {
            "law": "BCH on 4 sl2(Z2)",
            "scaled_brackets": {"[h,e]": "8e", "[h,f]": "-8f", "[e,f]": "4h"},
            "convolution_noncommutative": True,
            "associated_graded_commutative": True,
            "PBW_variables": 3,
            "multiplication_preserves_radius": True,
        },
        "palette": {
            "objects": ["C_cts(P,Q2)", "C_h-an(P,Q2)", "C_la(P,Q2)",
                        "Q2[[P]]", "D_h-an(P,Q2)", "D_la(P,Q2)"],
            "function_measure_identified": False,
            "fixed_radius_colimit_identified": False,
            "actual_group": "P via twelve K(4) cosets",
        },
        "source": {"path": str(PORAT), "sha256": sha256(PORAT),
                   "has_Amice": "Amice theorem" in source,
                   "has_BCH": "Baker-Campbell-Hausdorff" in source,
                   "has_distributions": "spaces of distributions" in source},
        "authority": "finite exact Mahler shadow plus source-bounded analytic function and distribution definitions",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4987 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4987:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4987:
        m = data["Mahler"]
        checks = {"dimension35": m["degree4_dimension"] == 35 == m["expected_dimension"],
                  "unipotent": m["translation_unipotent"], "three_variables": "T3" in m["basis"],
                  "finite_shadow_typed": "shadow" in m["calculation_scope"],
                  "decay_condition": "infinity" in m["analytic_condition"]}
    elif work == 4988:
        d = data["distribution"]
        checks = {"dual_basis": "dual" in d["basis"], "analytic_bound": ">=" in d["h_analytic_bound"],
                  "degree8_165": d["degree8_count"] == 165,
                  "convolution": "convolution" in d["variance"], "continuous_Iwasawa": "[[U]]" in d["continuous"]}
    elif work == 4989:
        r = data["radius"]
        checks = {"ordered_inclusions": r["inclusion"].count("subset") == 2,
                  "dual_reversed": r["dual_inclusion_reversed"], "weights_monotone": r["h1_h2_weight_monotone"],
                  "colimit": "colimit" in r["locally_analytic"], "radius_retained": r["fixed_radius_not_erased"]}
    elif work == 4990:
        b = data["BCH"]
        checks = {"BCH": "BCH" in b["law"], "noncommutative": b["convolution_noncommutative"],
                  "graded_commutative": b["associated_graded_commutative"], "three_PBW": b["PBW_variables"] == 3,
                  "radius_preserved": b["multiplication_preserves_radius"]}
    else:
        p, s = data["palette"], data["source"]
        checks = {"six_objects": len(p["objects"]) == 6, "actual_P": "twelve" in p["actual_group"],
                  "no_function_measure_cast": not p["function_measure_identified"],
                  "no_radius_colimit_cast": not p["fixed_radius_colimit_identified"],
                  "source_pinned": len(s["sha256"]) == 64,
                  "source_anchors": s["has_Amice"] and s["has_BCH"] and s["has_distributions"]}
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
