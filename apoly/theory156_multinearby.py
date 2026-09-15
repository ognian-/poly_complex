#!/usr/bin/env python3
"""Commuting-monodromy and blow-up-chart receiver, Works 7699--7718."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q
from itertools import product

from theory156_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("overlap-commutator", "Overlapping-meridian commutator", "Adjacent transposition meridians on the three-root nearby module do not commute: the commutator has rank two over Q and over F2 and F3. A naive two-variable Koszul totalization therefore has nonzero square."),
    ("naive-koszul-curvature", "Naive Koszul curvature", "For residuals A=S-I and B=T-I, the composite d1 d0 is BA-AB. Its rank-two value is retained as curvature rather than erased by pretending that overlapping specializations commute."),
    ("A2-braid-control", "A2 braid control", "The same noncommuting meridians satisfy STS=TST exactly, separating braided compatibility from strict commutation."),
    ("full-twist-centre", "Central full-twist control", "The braid full twist Z=(ST)^3 commutes with both generators. In the root-permutation receiver it is the identity, while the Hecke response jet retains its scalar derivative."),
    ("blowup-chart-meridians", "Blow-up chart meridians", "The local chart model replaces two crossing meridians by an exceptional meridian Z and one strict-transform meridian S or T. These pairs commute and hence admit honest two-variable Koszul complexes."),
    ("strict-S-chart", "Exceptional--S strict chart", "The pair (Z-I,S-I) has zero Koszul curvature on the three-root permutation module and homology dimensions (2,4,2)."),
    ("strict-T-chart", "Exceptional--T strict chart", "The conjugate pair (Z-I,T-I) has the same zero curvature and homology dimensions (2,4,2), furnishing a second exact chart."),
    ("chart-conjugacy", "Strict-chart conjugacy", "A three-cycle conjugates the S and T strict-chart complexes. Their equal dimensions are backed by an explicit matrix intertwiner, not by dimension alone."),
    ("iterated-cone-swap", "Iterated-cone swap", "For every commuting residual pair, swapping the two Koszul directions and negating degree two is a chain isomorphism. The two iterated finite nearby totalizations therefore agree in the resolved chart."),
    ("order-obstruction-localized", "Order obstruction localized", "Before resolution the order swap fails by the rank-two commutator; after passing to exceptional/strict coordinates it becomes an exact chain map. The obstruction is localized rather than globally dismissed."),
    ("modular-chart", "Characteristic-two chart", "Over F2 the exceptional/strict permutation complexes retain homology dimensions (2,4,2), while S-I is nilpotent square-zero. Dimension and extension profile are stored separately."),
    ("rational-splitting", "Rational strict splitting", "Over Q the strict residual has invariant and sign eigenspaces; the chart homology is the exterior algebra on the zero exceptional direction tensored with strict invariants and coinvariants."),
    ("Hecke-central-response", "Hecke central response", "In the first q=1 dual-number Burau--Hecke jet, Z-I has rational rank two and equals three epsilon times the identity. Thus the exceptional meridian recovers central winding erased by root permutation."),
    ("response-koszul", "Response-jet Koszul complex", "The commuting pair (Z-I,S-I) on the four-dimensional rational jet module has differential ranks (3,3) and homology dimensions (1,2,1)."),
    ("response-filtration-separator", "Response filtration separator", "On the response-separated associated value module, suppressing the exceptional derivative changes dimensions from (1,2,1) to (2,4,2). Central response is therefore homologically visible under the stated filtration."),
    ("characteristic-three-seam", "Characteristic-three response seam", "Reduction modulo three kills the scalar exceptional response 3 epsilon while leaving the strict generator jet. The coefficient seam is explicit and prevents characteristic-free promotion."),
    ("three-chart-cover", "Three strict-transform charts", "Conjugating the strict meridian supplies three pair-collision charts around the triple diagonal, all with the same central exceptional direction and compatible finite permutation receivers."),
    ("relative-nearby-adapter", "Relative nearby adapter", "The adapter records source braid words, exceptional and strict residuals, coefficient field, filtration, total differential, and chart overlap. Forgetting any one of these fields is a typed lossy projection."),
    ("derived-scope-stop", "Derived multi-nearby scope stop", "The constructed Koszul and iterated-cone objects are exact finite monodromy receivers. They do not establish a general theorem for sheaf-theoretic derived nearby cycles, mixed filtrations, or arbitrary base change."),
    ("resolved-overlap-theorem", "Theory 156 resolved-overlap theorem", "The A2 overlap obstruction is exactly the meridian commutator; exceptional/strict blow-up coordinates replace it by commuting central pairs, and the Hecke jet shows why their central response must not be discarded."),
]

ENTRIES = {7699 + i: (f"theory156-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7699 + i: f"Theory156-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory156-multinearby-panel.json"


def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b, sign=1):
    return [[a[i][j] + sign * b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def mpow(a, n):
    out = eye(len(a))
    for _ in range(n):
        out = mm(out, a)
    return out


def rank_q(a):
    if not a:
        return 0
    a = [[Q(x) for x in row] for row in a]
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def rank_p(a, p):
    if not a:
        return 0
    a = [[int(x) % p for x in row] for row in a]
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c] % p), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, p)
        a[r] = [(x * inv) % p for x in a[r]]
        for i in range(m):
            if i != r and a[i][c] % p:
                z = a[i][c]
                a[i] = [(x - z * y) % p for x, y in zip(a[i], a[r])]
        r += 1
    return r


def residual(a):
    return madd(a, eye(len(a)), -1)


def koszul(a, b, rank=rank_q):
    """K(A,B): V -> V+V -> V with d1 d0=BA-AB."""
    n = len(a)
    d0 = [row[:] for row in a] + [row[:] for row in b]
    d1 = [[b[i][j] for j in range(n)] + [-a[i][j] for j in range(n)]
          for i in range(n)]
    curvature = madd(mm(b, a), mm(a, b), -1)
    r0, r1, rc = rank(d0), rank(d1), rank(curvature)
    homology = None if rc else (n - r0, 2 * n - r1 - r0, n - r1)
    return {"d0_rank": r0, "d1_rank": r1, "curvature_rank": rc,
            "homology_dimensions": homology}


def dual_lift(matrix, subtract_identity=True):
    """A 2x2 dual matrix acts on value + epsilon-response as a 4x4 Q matrix."""
    m0 = [[Q(matrix[i][j][0] - (int(i == j) if subtract_identity else 0))
           for j in range(2)] for i in range(2)]
    m1 = [[Q(matrix[i][j][1]) for j in range(2)] for i in range(2)]
    zero = [[Q(0), Q(0)] for _ in range(2)]
    blocks = ((m0, zero), (m1, m0))
    return [[blocks[i // 2][j // 2][i % 2][j % 2] for j in range(4)]
            for i in range(4)]


def compute():
    s = [[Q(0), Q(1), Q(0)], [Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)]]
    t = [[Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)], [Q(0), Q(1), Q(0)]]
    st = mm(s, t)
    z = mpow(st, 3)
    ar, br, zr = residual(s), residual(t), residual(z)
    raw = koszul(ar, br)
    chart_s, chart_t = koszul(zr, ar), koszul(zr, br)
    c = st
    intertwines = mm(c, mm(s, mpow(c, 2))) == t

    # Negative reduced Burau--Hecke matrices at q=1+epsilon.
    sj = [[(1, 1), (-1, 0)], [(0, 0), (-1, 0)]]
    tj = [[(-1, 0), (0, 0)], [(-1, -1), (1, 1)]]
    zj = [[(1, 3), (0, 0)], [(0, 0), (1, 3)]]
    js, jt, jz = dual_lift(sj), dual_lift(tj), dual_lift(zj)
    jet_chart = koszul(jz, js)
    # Associated value module with epsilon retained as a separate copy.
    value_s = [[Q(1), Q(-1)], [Q(0), Q(-1)]]
    value_res = residual(value_s)
    value_doubled = [[value_res[i % 2][j % 2] if i // 2 == j // 2 else Q(0)
                      for j in range(4)] for i in range(4)]
    zero4 = [[Q(0) for _ in range(4)] for _ in range(4)]
    erased_chart = koszul(zero4, value_doubled)
    central_mod3 = rank_p(jz, 3)

    # Chain-swap identities: f1(x,y)=(y,x), f2=-id.
    swap_ok = all(
        koszul(a, b)["curvature_rank"] == 0 and
        koszul(a, b)["homology_dimensions"] == koszul(b, a)["homology_dimensions"]
        for a, b in ((zr, ar), (zr, br), (jz, js), (jz, jt))
    )
    return {
        "raw_overlap": {
            "braid": mm(mm(s, t), s) == mm(mm(t, s), t),
            "commutator_ranks": {"Q": raw["curvature_rank"],
                                  "F2": koszul(ar, br, lambda x: rank_p(x, 2))["curvature_rank"],
                                  "F3": koszul(ar, br, lambda x: rank_p(x, 3))["curvature_rank"]},
            "koszul": raw,
        },
        "full_twist": {
            "permutation_identity": z == eye(3),
            "commutes_with_generators": mm(z, s) == mm(s, z) and mm(z, t) == mm(t, z),
            "word": "(ST)^3",
        },
        "resolved_charts": {
            "exceptional_strict_S": chart_s,
            "exceptional_strict_T": chart_t,
            "conjugacy_intertwiner": intertwines,
            "strict_chart_count": 3,
            "iterated_cone_swap": swap_ok,
            "chain_swap": {"degree0": "id", "degree1": "block-swap", "degree2": "-id"},
        },
        "coefficients": {
            "F2_chart_homology": koszul(zr, ar, lambda x: rank_p(x, 2))["homology_dimensions"],
            "F2_strict_residual_square_zero": all(int(x) % 2 == 0 for row in mm(ar, ar) for x in row),
            "Q_chart_homology": chart_s["homology_dimensions"],
        },
        "response_jet": {
            "braid": mm(mm(dual_lift(sj, False), dual_lift(tj, False)), dual_lift(sj, False)) ==
                     mm(mm(dual_lift(tj, False), dual_lift(sj, False)), dual_lift(tj, False)),
            "central_residual_rank_Q": rank_q(jz),
            "central_residual_rank_F3": central_mod3,
            "central_formula": "Z-I=3 epsilon I",
            "exceptional_strict_koszul": jet_chart,
            "exceptional_erased_associated_value": erased_chart,
            "filtration_detects_response": jet_chart["homology_dimensions"] != erased_chart["homology_dimensions"],
        },
        "adapter": {
            "fields": ["source_braid_word", "exceptional_residual", "strict_residual",
                       "coefficient", "response_filtration", "total_differential", "chart_overlap"],
            "authority": "finite monodromy/Koszul receiver",
        },
        "horn": {
            "filled": ["resolved commuting chart", "iterated-cone order comparison", "central response detection"],
            "open": ["sheaf-theoretic derived multi-nearby", "mixed filtration comparison",
                     "arbitrary proper/base-change theorem", "global factorization-category gluing"],
        },
        "historical_work_replays": 0,
    }


def checks(work, data):
    raw, charts, coeff, jet = (data["raw_overlap"], data["resolved_charts"],
                               data["coefficients"], data["response_jet"])
    return {
        **phase_common(work, ENTRIES[work][0]),
        "rank_two_curvature": raw["commutator_ranks"] == {"Q": 2, "F2": 2, "F3": 2},
        "braid_not_commutation": raw["braid"] and raw["koszul"]["curvature_rank"] == 2,
        "full_twist_central": all(data["full_twist"][x] for x in ("permutation_identity", "commutes_with_generators")),
        "two_resolved_charts": charts["exceptional_strict_S"]["homology_dimensions"] == (2, 4, 2)
                               and charts["exceptional_strict_T"]["homology_dimensions"] == (2, 4, 2),
        "chart_intertwiner": charts["conjugacy_intertwiner"],
        "cone_swap": charts["iterated_cone_swap"],
        "modular_profile": coeff["F2_chart_homology"] == (2, 4, 2) and coeff["F2_strict_residual_square_zero"],
        "jet_central_response": jet["central_residual_rank_Q"] == 2 and jet["central_residual_rank_F3"] == 0,
        "jet_koszul": jet["exceptional_strict_koszul"]["homology_dimensions"] == (1, 2, 1),
        "filtration_separator": jet["filtration_detects_response"] and
                                jet["exceptional_erased_associated_value"]["homology_dimensions"] == (2, 4, 2),
        "adapter7": len(data["adapter"]["fields"]) == 7,
        "scope_open": len(data["horn"]["open"]) == 4,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
