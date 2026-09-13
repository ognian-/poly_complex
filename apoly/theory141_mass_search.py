#!/usr/bin/env python3
"""Parameterized coupled-mass search, Works 5182--5186."""
from __future__ import annotations

import argparse
import itertools
import json
import math

from theory141_common import ROOT, digest, emit, phase_common


DOCUMENTS = {
    5182: "theory141-parametric-coupled-A3-family.md",
    5183: "theory141-sign-gauge-quotient.md",
    5184: "theory141-coupled-mass-grid-search.md",
    5185: "theory141-coupled-radial-search.md",
    5186: "theory141-mass-search-verdict.md",
}
SLUGS = {w: "Theory141-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory141-mass-search-panel.json"


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b, scale=1.0):
    return [[a[i][j] + scale * b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def mscale(scale, a):
    return [[scale * x for x in row] for row in a]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def spectral2(a, scalar):
    """Scalar functional calculus for a real symmetric 2x2 matrix."""
    x, y, z = a[0][0], a[0][1], a[1][1]
    gap = math.hypot(x - z, 2.0 * y)
    if gap < 1e-14:
        return [[scalar(x), 0.0], [0.0, scalar(x)]]
    high, low = (x + z + gap) / 2.0, (x + z - gap) / 2.0
    slope = (scalar(high) - scalar(low)) / gap
    intercept = scalar(low) - slope * low
    return [[intercept + slope * x, slope * y],
            [slope * y, intercept + slope * z]]


def response(a, b, c):
    """Source trace-mass response for A=(a,0)^T and B=(b,c)."""
    A, At, B, Bt = [[a], [0.0]], [[a, 0.0]], [[b, c]], [[b], [c]]
    h0 = [[a * a]]
    h1 = madd(mscale(-1.0, mm(A, At)), mm(Bt, B))
    h2 = [[-(b * b + c * c)]]
    kfun = lambda x: -math.atan2(1.0, x)
    gfun = lambda x: x / math.hypot(x, 1.0)
    k0, k1, k2 = [[kfun(h0[0][0])]], spectral2(h1, kfun), [[kfun(h2[0][0])]]
    dAs = madd(mscale(-1.0, mm(k0, At)), mm(At, k1))
    dBs = madd(mscale(-1.0, mm(k1, Bt)), mm(Bt, k2))
    dh0 = mm(dAs, A)
    dh1 = madd(mscale(-1.0, mm(A, dAs)), mm(dBs, B))
    dh2 = mscale(-1.0, mm(B, dBs))
    g0, g1, g2 = [[gfun(h0[0][0])]], spectral2(h1, gfun), [[gfun(h2[0][0])]]
    terms = [trace(mm(g, dh)) for g, dh in zip((g0, g1, g2), (dh0, dh1, dh2))]
    return {"parameters": [a, b, c], "terms": terms, "total": sum(terms),
            "middle_off_diagonal": h1[0][1]}


def compute():
    magnitudes = (0.25, 0.5, 1.0, 2.0, 4.0)
    signed = tuple(sign * x for x in magnitudes for sign in (-1.0, 1.0))
    grid = [response(a, b, c) for a, b, c in itertools.product(signed, repeat=3)]
    canonical = [response(a, b, c) for a, b, c in itertools.product(magnitudes, repeat=3)]
    sign_orbits = []
    for a, b, c in ((0.25, 1.0, 4.0), (0.5, 2.0, 1.0), (2.0, 0.5, 4.0)):
        values = [response(sa * a, sb * b, sc * c)["total"]
                  for sa, sb, sc in itertools.product((-1.0, 1.0), repeat=3)]
        sign_orbits.append({"absolute_parameters": [a, b, c], "values": values,
                            "spread": max(values) - min(values)})
    scales = tuple(2.0 ** k for k in range(-4, 5))
    rays = {name: [response(scale * a, scale * b, scale * c)["total"]
                   for scale in scales]
            for name, (a, b, c) in {
                "balanced": (1.0, 1.0, 1.0),
                "left-heavy": (4.0, 1.0, 0.5),
                "right-heavy": (0.5, 1.0, 4.0),
            }.items()}
    positive = [row for row in grid if row["total"] >= 0.0]
    term_positive = sum(any(term >= 0.0 for term in row["terms"]) for row in grid)
    result = {
        "family": {"dimensions": [1, 2, 1], "A": "(a,0)^T", "B": "(b,c)",
                   "domain": "nonzero signed dyadic grid", "analytic_branch": "principal"},
        "sign_quotient": {"tested_orbits": sign_orbits,
                          "maximum_spread": max(row["spread"] for row in sign_orbits),
                          "structural_reason": "orthogonal diagonal gauge conjugacy"},
        "grid": {"signed_points": len(grid), "absolute_orbits": len(canonical),
                 "negative": len(grid) - len(positive), "nonnegative": len(positive),
                 "largest_response": max(row["total"] for row in grid),
                 "smallest_response": min(row["total"] for row in grid),
                 "rows_with_nonnegative_vertex_term": term_positive,
                 "sample_digest": digest(grid)},
        "rays": {"scales": scales, "profiles": rays,
                 "all_negative": all(x < 0.0 for row in rays.values() for x in row),
                 "approaches_zero_at_small_scale": all(abs(row[0]) < abs(row[4]) for row in rays.values())},
        "interpretation": {"counterexample_found": bool(positive),
                           "theorem_from_grid": False,
                           "candidate_next": "derive arrowwise operator-monotonicity or find a sign wall outside this slice"},
        "historical_replays": 0,
    }
    return result


def run(work, write=False):
    p = compute()
    if write and work == 5186:
        PANEL.write_text(json.dumps(p, sort_keys=True, indent=2) + "\n")
    extras = {
        5182: {"three_parameters": p["family"]["A"] == "(a,0)^T" and p["family"]["B"] == "(b,c)",
               "coupled_slice": p["family"]["dimensions"] == [1, 2, 1], "principal": p["family"]["analytic_branch"] == "principal"},
        5183: {"three_orbits": len(p["sign_quotient"]["tested_orbits"]) == 3,
               "eight_signs_each": all(len(x["values"]) == 8 for x in p["sign_quotient"]["tested_orbits"]),
               "invariant": p["sign_quotient"]["maximum_spread"] < 1e-12,
               "gauge_reason": "gauge" in p["sign_quotient"]["structural_reason"]},
        5184: {"grid1000": p["grid"]["signed_points"] == 1000,
               "orbits125": p["grid"]["absolute_orbits"] == 125,
               "all_negative": p["grid"]["negative"] == 1000 and p["grid"]["nonnegative"] == 0,
               "digest": len(p["grid"]["sample_digest"]) == 64},
        5185: {"three_rays": len(p["rays"]["profiles"]) == 3,
               "nine_scales": len(p["rays"]["scales"]) == 9,
               "negative": p["rays"]["all_negative"],
               "small_scale": p["rays"]["approaches_zero_at_small_scale"]},
        5186: {"no_counterexample": not p["interpretation"]["counterexample_found"],
               "not_theorem": not p["interpretation"]["theorem_from_grid"],
               "next_named": "operator-monotonicity" in p["interpretation"]["candidate_next"],
               "no_replay": p["historical_replays"] == 0},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": p,
            "authority": "deterministic finite search; only conjugacy statements are structural"}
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
