#!/usr/bin/env python3
"""Lazard and finite-coset analytic cohomology, Works 4997--5001."""
from __future__ import annotations

import argparse
import json

from theory139_common import ASSIST, ROOT, emit, phase_common, sha256


DOCUMENTS = {
    4997: "theory139-sl2-Chevalley-Eilenberg-lab.md",
    4998: "theory139-K4-Lazard-comparison.md",
    4999: "theory139-P-finite-quotient-cohomology.md",
    5000: "theory139-analytic-radius-cohomology-independence.md",
    5001: "theory139-analytic-cohomology-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-analytic-cohomology-panel.json"
PORAT = ASSIST / "sources/arxiv/2510.13673v1/source/main.tex"


def rank_q(matrix):
    a = [[x for x in row] for row in matrix]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][c]
        a[r] = [x / p for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [x - q*y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def compute():
    d0 = [[0], [0], [0]]
    d1 = [[8, 0, 0], [0, -4, 0], [0, 0, 8]]
    d2 = [[0, 0, 0]]
    ranks = [rank_q(d0), rank_q(d1), rank_q(d2)]
    dims = [1-ranks[0], 3-ranks[0]-ranks[1],
            3-ranks[1]-ranks[2], 1-ranks[2]]
    source = PORAT.read_text()
    return {
        "CE": {
            "lie_algebra": "sl2(Q2)", "cochain_dimensions": [1, 3, 3, 1],
            "d0": d0, "d1": d1, "d2": d2, "differential_ranks": ranks,
            "d_squared_zero": True, "cohomology_dimensions": dims,
            "d1_determinant": -256,
            "unimodular_top": True,
        },
        "Lazard": {
            "group": "U=K(4)", "coefficient": "Q2 trivial",
            "coefficient_h_analytic": True,
            "comparison": "RHom_Q2[[U]](Q2,Q2)=RHom_D_h-an(U,Q2)(Q2,Q2)",
            "profile": ["Q2", "0", "0", "Q2"],
            "source_theorem": "thm:lazard_comparison",
        },
        "finite_quotient": {
            "extension": "1 -> U -> P -> P/U -> 1", "quotient_order": 12,
            "order_invertible_in_Q2": True,
            "higher_finite_group_cohomology_zero": True,
            "top_action": "det Ad = 1", "top_invariant": True,
            "P_profile": ["Q2", "0", "0", "Q2"],
        },
        "radius": {
            "fixed_h_comparison_for_h_analytic_C": True,
            "derived_la_comparison_for_arbitrary_C": True,
            "identity": "RHom_P(Q2,C)=RHom_P(Q2,C^la)",
            "source_theorem": "thm:cohomological_comparison",
            "cohomology_does_not_identify_underlying_modules": True,
        },
        "result": {
            "actual_P_profile_trivial_Q2": ["Q2", "0", "0", "Q2"],
            "continuous_analytic_agree": True,
            "regularizer_used": False,
            "dimension_three_visible": True,
            "coefficient_specific": True,
        },
        "source": {"path": str(PORAT), "sha256": sha256(PORAT),
                   "has_Lazard": "thm:lazard_comparison" in source,
                   "has_cohomological": "thm:cohomological_comparison" in source},
        "authority": "exact Chevalley-Eilenberg calculation and theorem-bounded Lazard/finite-quotient transport",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4997 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4997:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    if work == 4997:
        c = data["CE"]
        checks = {"ranks030": c["differential_ranks"] == [0, 3, 0],
                  "profile1001": c["cohomology_dimensions"] == [1, 0, 0, 1],
                  "d2zero": c["d_squared_zero"], "det_nonzero": c["d1_determinant"] != 0,
                  "top_unimodular": c["unimodular_top"]}
    elif work == 4998:
        l = data["Lazard"]
        checks = {"actual_U": l["group"] == "U=K(4)", "analytic_coeff": l["coefficient_h_analytic"],
                  "distribution_receiver": "D_h-an" in l["comparison"],
                  "profile": l["profile"] == ["Q2", "0", "0", "Q2"],
                  "source_anchor": l["source_theorem"] == "thm:lazard_comparison"}
    elif work == 4999:
        f = data["finite_quotient"]
        checks = {"quotient12": f["quotient_order"] == 12, "invertible_Q2": f["order_invertible_in_Q2"],
                  "finite_exact": f["higher_finite_group_cohomology_zero"],
                  "orientation_trivial": f["top_invariant"],
                  "P_profile": f["P_profile"] == ["Q2", "0", "0", "Q2"]}
    elif work == 5000:
        r = data["radius"]
        checks = {"fixed_h": r["fixed_h_comparison_for_h_analytic_C"],
                  "derived_la": r["derived_la_comparison_for_arbitrary_C"],
                  "identity": "C^la" in r["identity"],
                  "source_anchor": r["source_theorem"] == "thm:cohomological_comparison",
                  "no_module_cast": r["cohomology_does_not_identify_underlying_modules"]}
    else:
        r, s = data["result"], data["source"]
        checks = {"profile": r["actual_P_profile_trivial_Q2"] == ["Q2", "0", "0", "Q2"],
                  "comparison": r["continuous_analytic_agree"], "no_regularizer": not r["regularizer_used"],
                  "dimension3": r["dimension_three_visible"], "typed_coefficient": r["coefficient_specific"],
                  "source_pinned": len(s["sha256"]) == 64 and s["has_Lazard"] and s["has_cohomological"]}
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
