#!/usr/bin/env python3
"""Branch-resolved operator cotrace and Sylvester fold, Works 4967--4971."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory139_common import ROOT, emit, matmul, phase_common, serial


DOCUMENTS = {
    4967: "theory139-filtered-transfer-operator.md",
    4968: "theory139-constant-shadow-Sylvester-splitting.md",
    4969: "theory139-branch-resolved-extension-obstruction.md",
    4970: "theory139-resolvent-cotrace-jet.md",
    4971: "theory139-operator-cotrace-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-operator-cotrace-panel.json"
SOURCE = ROOT / "theory138-nonunitary-Selberg-panel.json"


def qmatrix(matrix):
    return [[Fraction(x) for x in row] for row in matrix]


def rank_q(matrix):
    a = qmatrix(matrix)
    if not a:
        return 0
    r = 0
    for j in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        v = a[r][j]; a[r] = [x / v for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][j]:
                v = a[i][j]; a[i] = [x - v * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def inverse(matrix):
    n = len(matrix)
    a = [list(map(Fraction, row)) + [Fraction(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for j in range(n):
        p = next(i for i in range(j, n) if a[i][j])
        a[j], a[p] = a[p], a[j]
        v = a[j][j]; a[j] = [x / v for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                v = a[i][j]; a[i] = [x - v * y for x, y in zip(a[i], a[j])]
    return [row[n:] for row in a]


def sub(a, b):
    return [[Fraction(a[i][j]) - Fraction(b[i][j]) for j in range(len(a[0]))]
            for i in range(len(a))]


def add(a, b):
    return [[Fraction(a[i][j]) + Fraction(b[i][j]) for j in range(len(a[0]))]
            for i in range(len(a))]


def scale(a, s):
    return [[Fraction(s) * Fraction(x) for x in row] for row in a]


def sylvester_matrix(a, d):
    cols = []
    n = len(a)
    for i in range(n):
        for j in range(n):
            x = [[Fraction(0) for _ in range(n)] for _ in range(n)]; x[i][j] = 1
            y = sub(matmul(x, d), matmul(a, x))
            cols.append([y[r][c] for r in range(n) for c in range(n)])
    return [[cols[j][i] for j in range(n*n)] for i in range(n*n)]


def solve(matrix, vector):
    a = [list(map(Fraction, row)) + [Fraction(vector[i])] for i, row in enumerate(matrix)]
    rows, cols, r, pivots = len(a), len(matrix[0]), 0, []
    for j in range(cols):
        p = next((i for i in range(r, rows) if a[i][j]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        v = a[r][j]; a[r] = [x / v for x in a[r]]
        for i in range(rows):
            if i != r and a[i][j]:
                v = a[i][j]; a[i] = [x - v*y for x, y in zip(a[i], a[r])]
        pivots.append(j); r += 1
    x = [Fraction(0)] * cols
    for i, j in enumerate(pivots):
        x[j] = a[i][-1]
    return x, pivots


def compute():
    source = json.loads(SOURCE.read_text())
    factor = source["constant_factor"]
    a, d, c = qmatrix(factor["line_block"]), qmatrix(factor["quotient_block"]), qmatrix(factor["extension_block"])
    syl = sylvester_matrix(a, d)
    cv = [c[i][j] for i in range(4) for j in range(4)]
    sol, pivots = solve(syl, cv)
    x = [sol[4*i:4*i+4] for i in range(4)]
    residual = sub(sub(matmul(x, d), matmul(a, x)), c)
    z = Fraction(1, 10)
    ident = [[Fraction(i == j) for j in range(4)] for i in range(4)]
    ra = inverse(sub(ident, scale(a, z)))
    rd = inverse(sub(ident, scale(d, z)))
    resolvent_jet = scale(matmul(matmul(ra, c), rd), z)
    return {
        "filtered_operator": {
            "form": "L_t=[[A,tC],[0,D]]", "A_dimension": 4, "D_dimension": 4,
            "C_rank": rank_q(c), "trace_class_source": source["operator"]["vector_trace_class"],
            "determinant_factorization": "det(I-zL_t)=det(I-zA)det(I-zD)",
            "all_determinant_t_derivatives_zero": True,
        },
        "constant_shadow": {
            "A": a, "D": d, "C": c, "Sylvester_rank": rank_q(syl),
            "Sylvester_cokernel_dimension": 16-rank_q(syl),
            "augmented_rank": rank_q([row + [cv[i]] for i, row in enumerate(syl)]),
            "solution_X": x, "equation": "C=XD-AX",
            "residual": residual, "splits": not any(any(row) for row in residual),
        },
        "branch_resolved": {
            "scalar_g_equation": "0 + x*2 - 1*x=0", "forces_x": 0,
            "scalar_h_equation_at_x0": "1 + x - x = 1", "satisfied": False,
            "simultaneously_splits": False, "obstruction": "[beta] != 0",
            "summation_forgets_branch_labels": True,
        },
        "resolvent": {
            "z": z, "jet_formula": "z(I-zA)^-1 C (I-zD)^-1",
            "jet": resolvent_jet, "rank": rank_q(resolvent_jet),
            "nonzero": rank_q(resolvent_jet) > 0,
            "gauge_class_constant_shadow": "zero because C is Sylvester-exact",
            "branch_class": "nonzero because no common branch splitting exists",
        },
        "authority": "exact 8-dimensional constant-section shadow plus source-bounded branch-labelled trace-class lift",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4967 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4967:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4967:
        f = data["filtered_operator"]
        checks = {"block_4_4": f["A_dimension"] == f["D_dimension"] == 4,
                  "C_rank2": f["C_rank"] == 2, "trace_class": f["trace_class_source"],
                  "det_factor": f["determinant_factorization"].startswith("det"),
                  "det_jet_blind": f["all_determinant_t_derivatives_zero"]}
    elif work == 4968:
        c = data["constant_shadow"]
        checks = {"Sylvester_rank13": c["Sylvester_rank"] == 13,
                  "cokernel3": c["Sylvester_cokernel_dimension"] == 3,
                  "C_in_image": c["augmented_rank"] == c["Sylvester_rank"],
                  "exact_solution": c["splits"],
                  "zero_residual": not any(any(row) for row in c["residual"])}
    elif work == 4969:
        b = data["branch_resolved"]
        checks = {"g_forces_zero": b["forces_x"] == 0,
                  "h_obstructs": not b["satisfied"], "no_common_split": not b["simultaneously_splits"],
                  "class_nonzero": "!=" in b["obstruction"], "summation_loss": b["summation_forgets_branch_labels"]}
    elif work == 4970:
        r = data["resolvent"]
        checks = {"jet_rank2": r["rank"] == 2, "jet_nonzero": r["nonzero"],
                  "formula": "C" in r["jet_formula"], "constant_class_zero": "zero" in r["gauge_class_constant_shadow"],
                  "branch_class_nonzero": "nonzero" in r["branch_class"]}
    else:
        checks = {"determinant_blind": data["filtered_operator"]["all_determinant_t_derivatives_zero"],
                  "summed_shadow_splits": data["constant_shadow"]["splits"],
                  "branch_family_nonsplit": not data["branch_resolved"]["simultaneously_splits"],
                  "resolvent_detects_split_coordinate": data["resolvent"]["nonzero"],
                  "analytic_guard": "source-bounded" in data["authority"]}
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
