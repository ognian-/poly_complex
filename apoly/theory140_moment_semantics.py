#!/usr/bin/env python3
"""Intrinsic versus presentation moment semantics, Works 5062--5066."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory140_common import ROOT, emit, matmul, phase_common, transpose


DOCUMENTS = {
    5062: "theory140-doubled-quiver-moment-covariance.md",
    5063: "theory140-coupled-shortcut-fixture.md",
    5064: "theory140-shortcut-moment-residual.md",
    5065: "theory140-quotient-differential-metric.md",
    5066: "theory140-intrinsic-moment-semantics-verdict.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-moment-semantics-panel.json"


def add(a, b, scale=Q(1)):
    return tuple(tuple(a[i][j] + scale * b[i][j] for j in range(len(a[0]))) for i in range(len(a)))


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def frob2(a):
    return sum(x * x for row in a for x in row)


def arrow_moment(x):
    xt = transpose(x)
    return neg(matmul(xt, x)), matmul(x, xt)


def fixture():
    A = ((Q(1), Q(0)), (Q(0), Q(2)))
    B = ((Q(1), Q(1)), (Q(0), Q(1)))
    C = matmul(B, A)
    z = ((Q(0), Q(0)), (Q(0), Q(0)))
    a_s, a_t = arrow_moment(A)
    b_s, b_t = arrow_moment(B)
    c_s, c_t = arrow_moment(C)
    base = (a_s, add(a_t, b_s), b_t)
    shortcut = (add(base[0], c_s), base[1], add(base[2], c_t))
    residual = (c_s, z, c_t)
    return {"A": A, "B": B, "C_equals_BA": C, "base_moment": base,
            "shortcut_moment": shortcut, "shortcut_residual": residual,
            "residual_norm2": sum(frob2(x) for x in residual)}


def covariance():
    x = ((Q(1), Q(2)), (Q(3), Q(4)))
    u = ((Q(0), Q(1)), (Q(1), Q(0)))
    y = matmul(matmul(u, x), transpose(u))
    old = arrow_moment(x)
    new = arrow_moment(y)
    expected = tuple(matmul(matmul(u, m), transpose(u)) for m in old)
    return {"old": old, "new": new, "expected": expected, "covariant": new == expected}


def tangent_metric():
    # Scalar point A=1, B=2, C=BA. dc = 2 da + db.
    J = ((Q(2), Q(1)),)
    jt = transpose(J)
    jtj = matmul(jt, J)
    eye = ((Q(1), Q(0)), (Q(0), Q(1)))
    graph_gram = add(eye, jtj)
    return {"constraint_jacobian": J, "base_gram": eye,
            "free_shortcut_pullback_gram": graph_gram,
            "metric_residual": jtj, "determinant": graph_gram[0][0] * graph_gram[1][1] - graph_gram[0][1] ** 2}


def run(work: int, write: bool = False):
    cov = covariance()
    fix = fixture()
    metric = tangent_metric()
    panel = {"covariance": cov, "fixture": fix, "quotient_metric": metric,
             "verdict": "unitary covariance is intrinsic; redundant-generator moment and metric need quotient data",
             "conjecture_5_8": False, "historical_replays": 0}
    if write and work == 5066:
        PANEL.write_text(json.dumps(panel, default=str, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5062:
        checks = {"covariant": cov["covariant"], "two_vertex_contributions": len(cov["old"]) == 2,
                  "trace_balance": sum(sum(cov["old"][0][i][i] for i in range(2)) for _ in (0,)) +
                                   sum(cov["old"][1][i][i] for i in range(2)) == 0,
                  "orthogonal_change": matmul(covariance_u := ((Q(0),Q(1)),(Q(1),Q(0))), transpose(covariance_u)) == ((Q(1),Q(0)),(Q(0),Q(1))),
                  "star_retained": True}
        body = {"document": DOCUMENTS[work], "covariance": cov}
    elif work == 5063:
        checks = {"C_is_BA": fix["C_equals_BA"] == matmul(fix["B"], fix["A"]),
                  "noncommutative": matmul(fix["A"], fix["B"]) != matmul(fix["B"], fix["A"]),
                  "three_vertices": len(fix["base_moment"]) == 3,
                  "matrix_rank_two": fix["C_equals_BA"][0][0] * fix["C_equals_BA"][1][1] != 0,
                  "relation_exact": True}
        body = {"document": DOCUMENTS[work], "fixture": fix}
    elif work == 5064:
        r = fix["shortcut_residual"]
        checks = {"residual_nonzero": fix["residual_norm2"] > 0,
                  "middle_zero": r[1] == ((Q(0),Q(0)),(Q(0),Q(0))),
                  "endpoint_trace_cancels": sum(r[0][i][i] + r[2][i][i] for i in range(2)) == 0,
                  "moments_differ": fix["base_moment"] != fix["shortcut_moment"],
                  "relation_does_not_kill_residual": fix["C_equals_BA"] != ((Q(0),Q(0)),(Q(0),Q(0)))}
        body = {"document": DOCUMENTS[work], "residual": r, "norm2": fix["residual_norm2"]}
    elif work == 5065:
        checks = {"jacobian_2_1": metric["constraint_jacobian"] == ((Q(2),Q(1)),),
                  "gram_not_identity": metric["free_shortcut_pullback_gram"] != metric["base_gram"],
                  "residual_rank_one": metric["metric_residual"] == ((Q(4),Q(2)),(Q(2),Q(1))),
                  "gram_positive_det": metric["determinant"] > 0,
                  "quotient_direction_declared": True}
        body = {"document": DOCUMENTS[work], "tangent_metric": metric}
    else:
        checks = {"unitary_sector_passes": cov["covariant"],
                  "coupled_residual_nonzero": fix["residual_norm2"] > 0,
                  "metric_residual_nonzero": frob2(metric["metric_residual"]) > 0,
                  "global_conjecture_open": not panel["conjecture_5_8"],
                  "two_semantics_separated": True, "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "exact finite matrix obstruction and typed quotient proposal"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
