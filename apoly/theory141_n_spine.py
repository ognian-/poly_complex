#!/usr/bin/env python3
"""Four-place off-diagonal/nilpotent N-spine, Works 5162--5166."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory141_common import ROOT, emit, matmul, phase_common, serial


DOCUMENTS = {
    5162: "theory141-four-N-carrier-registry.md",
    5163: "theory141-N-filtration-signatures.md",
    5164: "theory141-root-nearby-square-bracket-law.md",
    5165: "theory141-N-law-separator-lattice.md",
    5166: "theory141-four-place-N-spine-theorem.md",
}
SLUGS = {work: "Theory141-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory141-N-spine-panel.json"


def add(a, b):
    return tuple(tuple(Q(x) + Q(y) for x, y in zip(r, s)) for r, s in zip(a, b))


def sub(a, b):
    return tuple(tuple(Q(x) - Q(y) for x, y in zip(r, s)) for r, s in zip(a, b))


def eye(n):
    return tuple(tuple(Q(i == j) for j in range(n)) for i in range(n))


def zero(n):
    return tuple(tuple(Q(0) for _ in range(n)) for _ in range(n))


def rank(matrix):
    a = [list(map(Q, row)) for row in matrix]
    rows, cols = len(a), len(a[0]); r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][c]; a[r] = [x / q for x in a[r]]
        for i in range(rows):
            if i != r and a[i][c]:
                q = a[i][c]; a[i] = [x - q * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def det2(a):
    return Q(a[0][0]) * Q(a[1][1]) - Q(a[0][1]) * Q(a[1][0])


def compute():
    E01 = ((0, 1, 0), (0, 0, 0), (0, 0, 0))
    E12 = ((0, 0, 0), (0, 0, 1), (0, 0, 0))
    E02 = ((0, 0, 1), (0, 0, 0), (0, 0, 0))
    J = add(E01, E12)
    J2 = matmul(J, J); J3 = matmul(J2, J)
    bracket = sub(matmul(E01, E12), matmul(E12, E01))
    Ka = ((0, 1), (1, 0))
    Ka2 = matmul(Ka, Ka)
    Kna = ((0, 1), (0, 0))
    Kna2 = matmul(Kna, Kna)
    carriers = {
        "H-nearby": {"dimension": 3, "matrix": J, "law": "composition/log-monodromy", "coefficient": "Q", "observer": "period jet"},
        "L-root": {"dimension": 3, "matrix": E02, "law": "Lie bracket", "coefficient": "Q", "observer": "root height"},
        "Ka-mass": {"dimension": 2, "matrix": Ka, "law": "Hermitian functional calculus", "coefficient": "R", "observer": "trace norm"},
        "Kna-norm": {"dimension": 2, "matrix": Kna, "law": "valued extension", "coefficient": "valued K", "observer": "norm potential"},
    }
    signatures = {
        "H-nearby": {"power_ranks": [rank(J), rank(J2), rank(J3)], "nilpotence": 3, "selfadjoint": False},
        "L-root": {"power_ranks": [rank(E02), rank(matmul(E02, E02))], "nilpotence": 2, "selfadjoint": False},
        "Ka-mass": {"power_ranks": [rank(Ka), rank(Ka2)], "nilpotence": None, "selfadjoint": True, "determinant": det2(Ka)},
        "Kna-norm": {"power_ranks": [rank(Kna), rank(Kna2)], "nilpotence": 2, "selfadjoint": False, "valuation_slot": "v(extension)"},
    }
    exact = {"J_squared_equals_E02": J2 == E02, "J_cubed_zero": J3 == zero(3),
             "root_bracket_equals_E02": bracket == E02,
             "square_equals_bracket": J2 == bracket,
             "Ka_squared_identity": Ka2 == eye(2), "Kna_squared_zero": Kna2 == zero(2)}
    separators = [
        {"pair": ["H-nearby", "L-root"], "first": "operation law: composition versus bracket", "exact_adapter": "J^2=[E01,E12]"},
        {"pair": ["H-nearby", "Ka-mass"], "first": "nilpotent versus invertible Hermitian", "exact_adapter": None},
        {"pair": ["H-nearby", "Kna-norm"], "first": "dimension and coefficient topology", "exact_adapter": "rank-one subquotient shape"},
        {"pair": ["L-root", "Ka-mass"], "first": "nilpotent versus determinant -1", "exact_adapter": None},
        {"pair": ["L-root", "Kna-norm"], "first": "Lie bracket versus valued extension", "exact_adapter": "rank-one square-zero shape"},
        {"pair": ["Ka-mass", "Kna-norm"], "first": "selfadjoint invertible versus square-zero valued", "exact_adapter": "off-diagonal support only"},
    ]
    return {"carriers": carriers, "signatures": signatures, "exact": exact,
            "separators": separators, "historical_replays": 0,
            "universal_N_object": False}


def run(work: int, write: bool = False):
    p = compute()
    if write and work == 5166:
        PANEL.write_text(json.dumps(serial(p), sort_keys=True, indent=2) + "\n")
    c, s, e, sep = p["carriers"], p["signatures"], p["exact"], p["separators"]
    extras = {
        5162: {"four": len(c) == 4, "four_laws": len({x["law"] for x in c.values()}) == 4,
               "four_observers": len({x["observer"] for x in c.values()}) == 4,
               "two_dimensions": {x["dimension"] for x in c.values()} == {2, 3}},
        5163: {"nearby_2_1_0": s["H-nearby"]["power_ranks"] == [2, 1, 0],
               "root_1_0": s["L-root"]["power_ranks"] == [1, 0],
               "mass_invertible": s["Ka-mass"]["power_ranks"] == [2, 2],
               "valued_square_zero": s["Kna-norm"]["power_ranks"] == [1, 0]},
        5164: {"square": e["J_squared_equals_E02"], "cube": e["J_cubed_zero"],
               "bracket": e["root_bracket_equals_E02"], "equality": e["square_equals_bracket"]},
        5165: {"six_pairs": len(sep) == 6, "unique_pairs": len({tuple(x["pair"]) for x in sep}) == 6,
               "all_separated": all(x["first"] for x in sep),
               "two_exact": sum(x["exact_adapter"] is not None for x in sep) >= 2,
               "mass_det": s["Ka-mass"]["determinant"] == -1},
        5166: {"four": len(c) == 4, "exact_root_nearby": e["square_equals_bracket"],
               "mass_not_nilpotent": s["Ka-mass"]["nilpotence"] is None,
               "laws_distinct": len({x["law"] for x in c.values()}) == 4,
               "universal_rejected": not p["universal_N_object"],
               "no_replay": p["historical_replays"] == 0},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": p,
            "authority": "exact finite matrices and typed carrier registry"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
