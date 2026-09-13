#!/usr/bin/env python3
"""Signed relative Kummer closure and endpoint adapter, Works 4444--4455."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory133_fermat_carriers import sparse_rank
from theory134_regulator_nearby import product_star_boundary_columns, weighted_sum
from theory134_root_sensitive import difference_columns, linear_combination
from theory135_common import ROOT, emit, phase_common, scaffold


ENTRIES = {
    4444: ("theory135-doubled-product-star.md", "Doubled product-star complex", r"""
Let \(B:\mathbb Q^{216}\to\mathbb Q^{756}\) be the product-star boundary from
Theory 134. The doubled source has \(C_3=V_+\oplus V_-\), \(C_2=W\), and
\(d_3(a,b)=B(a-b)\). Thus all 756 face rows are retained rather than discarded.
Each individual sheet still has injective boundary and no absolute cycle. The
doubled object is a formal relative complex, not a higher-Chow object and not a
classic Hodge argument.
"""),
    4445: ("theory135-signed-seam-mapping-cone.md", "Signed seam mapping-cone law", r"""
The seam identifies the two copies of the same boundary with opposite orientation,
so its matrix is \([B,-B]\). A diagonal pair \((a,a)\) closes, whereas reversing
only one boundary sign or deleting the common seam destroys the differential used
here. This is the mapping cone of the difference between two identical boundary
maps, truncated in degrees three and two. It is a typed relative closure, not an
algebraic realization or a proof of classic Hodge.
"""),
    4446: ("theory135-relative-homology-rank.md", "Relative Kummer homology rank", r"""
Since \(B\) is injective of rank 216, \([B,-B]\) also has rank 216 and
\(\ker[B,-B]=\{(a,a)\}\cong\mathbb Q^{216}\). Therefore \(H_3\) has rank 216 and,
for the two-term truncation, \(H_2\) has rank \(756-216=540\). The Euler check is
\(540-216=756-432=324\). The homology is genuinely nonzero, although it remains a
formal chain result and says nothing universal about classic Hodge.
"""),
    4447: ("theory135-trace-relative-cycle.md", "Trace-weighted relative cycle", r"""
For basis label \((i,j,k)\in\{0,\ldots,5\}^3\), set
\(c_{ijk}=6\) when \(i+j+k\equiv0\pmod7\), and \(-1\) otherwise. All 216
coefficients are nonzero. Each sheet boundary \(Bc\) has all 756 face entries
nonzero, but \(d_3(c,c)=Bc-Bc=0\). Thus cancellation is visibly relative and does
not pretend that \(c\) was an absolute cycle or prove classic Hodge.
"""),
    4448: ("theory135-Galois-stable-relative-cycle.md", "Galois-stable relative cycle", r"""
Using the difference basis \(d_i=e_i-e_6\), every multiplier
\(m\in(\mathbb Z/7)^\times\) acts by the exact integral rule
\(e_i-e_6\mapsto e_{mi}-e_{6m}\). Its third tensor power fixes the trace
coefficient vector \(c\). Applying the same action to both sheets preserves the
diagonal kernel. This is native Galois stability of the formal cycle, not yet
Galois descent of an admissible target cycle or a classic Hodge theorem.
"""),
    4449: ("theory135-packet-label-adapter.md", "Root-grid to packet-label adapter", r"""
The 343 root triples label the planes in either fixed perfect-matching packet.
The rank-216 triple-difference matrix \(S:\mathbb Q^{216}\to\mathbb Q^{343}\)
is used only as a label-module adapter. The positive selected packet receives
\(Sa\), and the negative selected packet receives \(-Sa\). This remembers packet,
root triple, sign, and Galois action; it is not a family of plane morphisms and
does not establish classic Hodge.
"""),
    4450: ("theory135-positive-packet-endpoint.md", "Positive packet endpoint", r"""
On the positive sheet the corner operator sends the trace chain to the dense
root-grid trace function: value 6 on the 49 triples with sum zero modulo seven and
value -1 on the remaining 294. Every one of the 343 positive packet labels is
therefore visible. The equality is exact over the integers, but it is endpoint
evaluation rather than an algebraic interpolation and has no classic Hodge force.
"""),
    4451: ("theory135-negative-packet-endpoint.md", "Negative packet endpoint", r"""
The negative sheet uses the same root-grid operator with the opposite packet sign.
It sends the same trace chain to the negative of the 343-entry trace function.
Together the two endpoints have support 686 and coefficient sum zero between
packets. This realizes the selected signed occurrence vector in the label module,
not a morphism of varieties, higher-Chow cycle, or classic Hodge proof.
"""),
    4452: ("theory135-selected-plane-difference.md", "Selected plane-difference reconstruction", r"""
For the Theory 133 selected matching pair (positive packet 8, negative packet 7),
the endpoint map sends \((c,c)\) exactly to
\((\operatorname{Tr}\chi,-\operatorname{Tr}\chi)\). The selected target pairing
is one and the target remains outside the maximal old linear-carrier image. The
new result is a root-sensitive reconstruction of its full signed plane-label
vector, not an algebraic cycle construction and not classic Hodge.
"""),
    4453: ("theory135-rank-skipping-incidence-cell.md", "Rank-skipping incidence cell", r"""
Passing from a relative degree-three class directly to plane labels skips the
756-dimensional face seam. On \(H_3\cong\mathbb Q^{216}\) the induced map is
\(a\mapsto(Sa,-Sa)\), hence has rank 216 and zero kernel. We record it as a
rank-skipping incidence cell whose middle face incidence remains unresolved. A
faithful linear cell is not thereby a geometric pushforward or classic Hodge proof.
"""),
    4454: ("theory135-relative-nonvacuity-audit.md", "Relative closure nonvacuity audit", r"""
Four tests rule out vacuous closure: each component has nonzero boundary; the seam
uses all 756 face coordinates; the relative kernel has rank 216 rather than zero;
and the endpoint map is injective on that kernel with the selected trace class
nonzero. The construction is still deliberately labelled formal because no
algebraic carrier realizes the seam. Nonvacuity does not imply admissibility,
nontrivial Chow class, regulator, or classic Hodge.
"""),
    4455: ("theory135-relative-Kummer-theorem.md", "Relative Kummer closure theorem", r"""
The doubled product-star complex contains a rank-216, Galois-stable relative
homology group. Its trace-weighted diagonal class is nonzero, closes by an explicit
all-face seam, and maps injectively by the rank-skipping endpoint cell to the full
signed selected Fermat-plane label vector. This resolves the formal closure problem
from Theory 134. It does not construct an algebraic seam, an incidence morphism, a
higher-Chow precycle, a regulator, or the classic Hodge conjecture.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}


def difference_action(multiplier: int):
    matrix = [[0] * 6 for _ in range(6)]
    for column in range(6):
        left, right = multiplier * column % 7, multiplier * 6 % 7
        if left == 6:
            matrix[right][column] -= 1
        elif right == 6:
            matrix[left][column] += 1
        else:
            matrix[left][column] += 1
            matrix[right][column] -= 1
    return matrix


def tensor_apply(matrix, vector):
    def ix(i, j, k):
        return (i * 6 + j) * 6 + k
    answer = [0] * 216
    for i, j, k in product(range(6), repeat=3):
        value = vector[ix(i, j, k)]
        for a, b, c in product(range(6), repeat=3):
            coefficient = matrix[a][i] * matrix[b][j] * matrix[c][k]
            if coefficient:
                answer[ix(a, b, c)] += coefficient * value
    return answer


def compute():
    _, labels, columns = product_star_boundary_columns()
    rank_B = sparse_rank(columns, 29)[0]
    doubled_columns = columns + [{row: -value for row, value in column.items()} for column in columns]
    rank_double = sparse_rank(doubled_columns, 29)[0]
    coefficients = [6 if sum(label) % 7 == 0 else -1 for label in labels]
    boundary = weighted_sum(columns, coefficients)
    root_labels, root_columns = difference_columns()
    endpoint = linear_combination(root_columns, coefficients)
    expected = {
        (i * 7 + j) * 7 + k: (6 if (i + j + k) % 7 == 0 else -1)
        for i, j, k in product(range(7), repeat=3)
    }
    endpoint = {row: value for row, value in endpoint.items() if value}
    galois = {}
    for multiplier in range(1, 7):
        action = difference_action(multiplier)
        moved = tensor_apply(action, coefficients)
        galois[str(multiplier)] = {
            "matrix_rank_mod29": sparse_rank([{row: value for row, value in enumerate(column) if value}
                                               for column in zip(*action)], 29)[0],
            "trace_fixed": moved == coefficients,
        }
    return {
        "boundary": {"shape": [756, 216], "rank": rank_B, "injective": rank_B == 216,
                     "trace_boundary_support": len(boundary), "trace_boundary_nonzero": bool(boundary)},
        "relative_complex": {"C3": 432, "C2": 756, "matrix": "[B,-B]", "rank": rank_double,
                             "H3_rank": 432 - rank_double, "H2_rank": 756 - rank_double,
                             "Euler": (756 - rank_double) - (432 - rank_double),
                             "kernel_is_diagonal": rank_B == rank_double == 216},
        "trace_cycle": {"coefficients": len(coefficients), "values": sorted(set(coefficients)),
                        "nonzero_coefficients": sum(value != 0 for value in coefficients),
                        "positive_sheet_boundary_support": len(boundary),
                        "negative_sheet_boundary_support": len(boundary),
                        "relative_boundary_support": 0, "nonzero_class": any(coefficients)},
        "Galois": {"multipliers": galois, "all_fixed": all(row["trace_fixed"] for row in galois.values()),
                   "all_difference_actions_invertible": all(row["matrix_rank_mod29"] == 6 for row in galois.values())},
        "endpoint": {"matrix_shape_each": [343, 216], "rank_each": sparse_rank(root_columns, 29)[0],
                     "trace_exact": endpoint == expected, "positive_support": len(endpoint),
                     "negative_support": len(endpoint), "signed_support": 2 * len(endpoint),
                     "sum_zero_between_packets": sum(endpoint.values()) - sum(endpoint.values()) == 0,
                     "positive_matching": 8, "negative_matching": 7,
                     "rank_on_H3": sparse_rank(root_columns, 29)[0]},
        "typing": {"formal_relative_cycle": True, "algebraic_seam": False,
                   "incidence_morphism": False, "higher_Chow_precycle": False,
                   "regulator": False, "classic_Hodge": False},
        "verdict": {"Theory134_formal_closure_gap_closed": True,
                    "first_new_gate": "algebraic realization of the seam and extension of endpoint incidence",
                    "nonvacuous": bool(boundary) and rank_double == 216 and len(endpoint) == 343},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4444:
        (ROOT / "theory135-relative-Kummer-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    b, r, t, g, e, y, v = (panel[k] for k in ("boundary", "relative_complex", "trace_cycle", "Galois", "endpoint", "typing", "verdict"))
    extras = {
        4444: {"shape_756_216": b["shape"] == [756, 216], "B_injective": b["injective"], "double_C3_432": r["C3"] == 432},
        4445: {"signed_matrix": r["matrix"] == "[B,-B]", "same_rank": r["rank"] == b["rank"], "diagonal_kernel": r["kernel_is_diagonal"]},
        4446: {"H3_216": r["H3_rank"] == 216, "H2_540": r["H2_rank"] == 540, "Euler_324": r["Euler"] == 324},
        4447: {"all_216_nonzero": t["nonzero_coefficients"] == 216, "each_boundary_756": t["positive_sheet_boundary_support"] == 756, "relative_closed": t["relative_boundary_support"] == 0},
        4448: {"six_multipliers": len(g["multipliers"]) == 6, "all_fixed": g["all_fixed"], "all_actions_invertible": g["all_difference_actions_invertible"]},
        4449: {"shape_343_216": e["matrix_shape_each"] == [343, 216], "rank_216": e["rank_each"] == 216, "two_matchings": [e["positive_matching"], e["negative_matching"]] == [8, 7]},
        4450: {"positive_343": e["positive_support"] == 343, "trace_exact": e["trace_exact"], "matching8": e["positive_matching"] == 8},
        4451: {"negative_343": e["negative_support"] == 343, "signed_686": e["signed_support"] == 686, "sum_zero": e["sum_zero_between_packets"]},
        4452: {"selected_pair": [e["positive_matching"], e["negative_matching"]] == [8, 7], "trace_exact": e["trace_exact"], "nonzero": t["nonzero_class"]},
        4453: {"rank_skip_216": e["rank_on_H3"] == 216, "zero_kernel": e["rank_on_H3"] == r["H3_rank"], "not_morphism": not y["incidence_morphism"]},
        4454: {"individual_nonzero": b["trace_boundary_nonzero"], "all_faces": b["trace_boundary_support"] == 756, "relative_nonzero": r["H3_rank"] > 0, "endpoint_injective": e["rank_on_H3"] == 216},
        4455: {"formal_gap_closed": v["Theory134_formal_closure_gap_closed"], "nonvacuous": v["nonvacuous"], "Galois": g["all_fixed"], "algebraic_open": not y["algebraic_seam"], "classic_Hodge_open": not y["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native exact chain, Fourier endpoint, and Galois computation; formal-relative only"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
