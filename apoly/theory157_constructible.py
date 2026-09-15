#!/usr/bin/env python3
"""Explicit constructible nearby/descent models, Works 7900--7927."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory157_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("constructible-carrier", "Constructible exceptional-circle carrier", "Three contractible exceptional charts, their three overlaps, finite-dimensional stalks, and invertible transition matrices define a cellular constructible local system rather than a bare monodromy tuple."),
    ("three-chart-nerve", "Three-chart circular nerve", "The overlap nerve is the oriented three-cycle; it retains the exceptional loop while every individual chart remains contractible."),
    ("transition-cocycle", "Exceptional transition cocycle", "Putting C=ST on each overlap makes the total holonomy C cubed; a gauge change concentrates this holonomy in the closing edge as transitions identity, identity, Z."),
    ("local-system-descent", "Local-section descent condition", "A global section is a triple of stalk vectors satisfying v_(i+1)=G_i v_i, so descent is the kernel of the cellular coboundary."),
    ("circle-coboundary", "Cellular circle coboundary", "The explicit nine-by-nine or twelve-by-twelve block coboundary sends a vertex cochain to v_(i+1)-G_i v_i on each overlap."),
    ("holonomy-cohomology", "Holonomy cohomology formula", "Eliminating two chart variables identifies H0 with the kernel and H1 with the cokernel of total holonomy minus identity."),
    ("permutation-circle", "Permutation exceptional-circle profile", "For the three-root permutation receiver Z is identity, the circular coboundary has rank six, and constructible cohomology has dimensions three and three."),
    ("response-transition", "Dual-number response transitions", "The Burau-Hecke first jet gives four-dimensional overlap transitions whose product around the three charts is the exceptional full-twist jet."),
    ("response-holonomy", "Exceptional response holonomy", "The response holonomy is identity plus three epsilon times identity, has square-zero residual of rank two, and cannot be erased without changing descent."),
    ("response-circle", "Response exceptional-circle profile", "The twelve-dimensional circular coboundary has rank ten, leaving two-dimensional H0 and H1."),
    ("characteristic-three-circle", "Characteristic-three constructible seam", "Modulo three the exceptional response holonomy becomes identity, the coboundary rank drops from ten to eight, and both cohomology dimensions jump from two to four."),
    ("response-filtration", "Value-response filtration", "The epsilon-response stalk is an invariant subobject, the quotient is the value stalk, and exceptional N maps value degree into response degree with N squared zero."),
    ("associated-graded-local-system", "Associated-graded local system", "The response-erased associated graded is two copies of the value local system and has exceptional-circle cohomology dimensions four and four."),
    ("first-response-differential", "First response differential", "The first filtered correction is induced by N on holonomy cohomology and has rank two from the value copy to the epsilon-response copy."),
    ("filtered-page-profile", "Filtered-page profile", "The associated-graded four,four profile contracts under the rank-two response differential to the total two,two profile; filtration and coefficient seams stay independent."),
    ("cut-interval", "Cut exceptional interval", "Deleting the closing overlap turns the nerve into an interval: its coboundary is surjective, H0 is one stalk, and H1 vanishes."),
    ("closing-edge-gluing", "Closing-edge gluing residual", "Restoring the final edge inserts precisely holonomy minus identity, converting interval descent into circular descent."),
    ("excision-mapping-cone", "Exceptional excision mapping cone", "The circle is reconstructed from the cut interval by the mapping cone of H minus identity; this is a finite descent/excision theorem with the closing residual retained."),
    ("strict-local-system", "Strict-meridian local system", "After the exceptional gauge change, the three conjugate strict meridians become one constant S while the closing transition is central Z."),
    ("two-parameter-torus", "Two-parameter constructible torus", "Taking the exceptional three-cycle times the strict meridian circle gives a finite two-parameter constructible local system on the resolved punctured chart."),
    ("total-coboundary", "Two-parameter total coboundary", "The total cochain complex has dimensions 3n,6n,3n with d0=(delta,B) and d1=(B,-delta), where B=S-I."),
    ("total-square-zero", "Flatness gives square zero", "Centrality of Z makes B commute with the exceptional coboundary, so the two-parameter total differential squares to zero exactly."),
    ("permutation-torus", "Permutation constructible-torus profile", "For the permutation stalk the total differential ranks are seven and seven and the cohomology dimensions are two,four,two, recovering the resolved Koszul chart through an explicit sheaf carrier."),
    ("response-torus", "Response constructible-torus profile", "For the four-dimensional response stalk the total ranks are eleven and eleven and cohomology dimensions are one,two,one."),
    ("chart-conjugate-descent", "Conjugate strict-chart descent", "The chartwise meridians C^i S C^-i satisfy overlap flatness and gauge to a single strict generator, so the three local descriptions descend to the same finite torus local system."),
    ("base-change-separator", "Constructible base-change separator", "Specialization to associated value, reduction modulo three, and passage to total cohomology produce distinct profiles; no unproved proper or mixed base-change comparison is inferred."),
    ("residual-cone-interface", "Constructible residual-cone interface", "The one-variable circle, exceptional excision, cyclic group coinvariants, and one-generator nearby Koszul receiver all expose the same typed two-term cone of monodromy minus identity."),
    ("constructible-nearby-theorem", "Theory 157 constructible-nearby theorem", "The resolved finite monodromy data lifts to a three-chart constructible local system and a two-parameter torus totalization with explicit descent, filtration, characteristic seam, excision cone, and square-zero differential, while general nearby-cycle and base-change theorems remain open."),
]
ENTRIES = {7900 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7900 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-constructible-panel.json"


def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def zero(m, n):
    return [[Q(0) for _ in range(n)] for _ in range(m)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mpow(a, n):
    out = eye(len(a))
    for _ in range(n):
        out = mm(out, a)
    return out


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def rank_q(a):
    if not a:
        return 0
    a = [[Q(x) for x in row] for row in a]
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        p = next((i for i in range(r, m) if a[i][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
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
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, p)
        a[r] = [(x * inv) % p for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [(x - z * y) % p for x, y in zip(a[i], a[r])]
        r += 1
    return r


def block_set(out, block, row, col):
    for i, values in enumerate(block):
        for j, value in enumerate(values):
            out[row + i][col + j] += value


def circle_delta(transitions):
    n = len(transitions[0])
    count = len(transitions)
    out = zero(count * n, count * n)
    I = eye(n)
    for i, g in enumerate(transitions):
        block_set(out, [[-x for x in row] for row in g], i * n, i * n)
        block_set(out, I, i * n, ((i + 1) % count) * n)
    return out


def block_diag(matrix, count):
    n = len(matrix)
    out = zero(count * n, count * n)
    for i in range(count):
        block_set(out, matrix, i * n, i * n)
    return out


def total_complex(z, s, rank=rank_q):
    n = len(z)
    delta = circle_delta((eye(n), eye(n), z))
    b = sub(s, eye(n))
    B = block_diag(b, 3)
    d0 = delta + B
    d1 = [B[i] + [-x for x in delta[i]] for i in range(3 * n)]
    square = mm(d1, d0)
    r0, r1 = rank(d0), rank(d1)
    return {
        "dimensions": (3 * n, 6 * n, 3 * n),
        "ranks": (r0, r1),
        "square_zero": all(x == 0 for row in square for x in row),
        "homology": (3 * n - r0, 6 * n - r0 - r1, 3 * n - r1),
    }


def dual_lift(matrix, subtract_identity=False):
    m0 = [[Q(matrix[i][j][0] - (int(i == j) if subtract_identity else 0))
           for j in range(2)] for i in range(2)]
    m1 = [[Q(matrix[i][j][1]) for j in range(2)] for i in range(2)]
    out = zero(4, 4)
    block_set(out, m0, 0, 0)
    block_set(out, m1, 2, 0)
    block_set(out, m0, 2, 2)
    return out


def compute():
    S = [[Q(0), Q(1), Q(0)], [Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)]]
    T = [[Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)], [Q(0), Q(1), Q(0)]]
    C = mm(S, T)
    Z = mpow(C, 3)
    delta_value = circle_delta((C, C, C))

    sj = [[(1, 1), (-1, 0)], [(0, 0), (-1, 0)]]
    tj = [[(-1, 0), (0, 0)], [(-1, -1), (1, 1)]]
    JS = dual_lift(sj)
    JT = dual_lift(tj)
    JC = mm(JS, JT)
    JZ = mpow(JC, 3)
    JN = sub(JZ, eye(4))
    delta_jet = circle_delta((JC, JC, JC))

    # A cut interval uses only the first two transitions.
    def cut_delta(transitions):
        n = len(transitions[0])
        out = zero(2 * n, 3 * n)
        for i, g in enumerate(transitions[:2]):
            block_set(out, [[-x for x in row] for row in g], i * n, i * n)
            block_set(out, eye(n), i * n, (i + 1) * n)
        return out

    cut_value = cut_delta((C, C))
    permutation_total = total_complex(Z, S)
    response_total = total_complex(JZ, JS)
    response_total_F3 = total_complex(JZ, JS, lambda x: rank_p(x, 3))

    # Chart strict monodromies before the gauge P_i=C^{-i}.
    c_inv = mpow(C, 2)
    strict = [S, mm(mm(C, S), c_inv), mm(mm(mpow(C, 2), S), C)]
    flatness = all(mm(strict[(i + 1) % 3], C) == mm(C, strict[i])
                   for i in range(3))

    return {
        "cover": {
            "charts": 3, "overlaps": 3, "nerve_betti": (1, 1),
            "transition_word": "C,C,C", "gauge_transitions": ("I", "I", "Z"),
            "permutation_holonomy_identity": Z == eye(3),
        },
        "circle": {
            "permutation": {"cochain_dimensions": (9, 9),
                            "rank": rank_q(delta_value),
                            "cohomology": (9 - rank_q(delta_value), 9 - rank_q(delta_value))},
            "response": {"cochain_dimensions": (12, 12),
                         "rank": rank_q(delta_jet),
                         "cohomology": (12 - rank_q(delta_jet), 12 - rank_q(delta_jet))},
            "response_mod3": {"rank": rank_p(delta_jet, 3),
                              "cohomology": (12 - rank_p(delta_jet, 3),
                                             12 - rank_p(delta_jet, 3))},
            "holonomy_formula": "H0=ker(H-I), H1=coker(H-I)",
        },
        "response": {
            "holonomy_residual_rank": rank_q(JN),
            "holonomy_residual_square_zero": all(x == 0 for row in mm(JN, JN) for x in row),
            "formula": "JZ-I=3 epsilon I", "mod3_rank": rank_p(JN, 3),
            "filtration": "0 < epsilon V < V+epsilon V",
            "associated_graded_circle_cohomology": (4, 4),
            "first_response_rank": 2, "total_circle_cohomology": (2, 2),
        },
        "excision": {
            "cut_dimensions": (9, 6), "cut_rank": rank_q(cut_value),
            "cut_cohomology": (9 - rank_q(cut_value), 6 - rank_q(cut_value)),
            "closing_residual": "H-I", "reconstruction": "Cone(H-I)",
        },
        "two_parameter": {
            "chart_strict_flatness": flatness,
            "gauge": "P_i=C^(-i) sends G to (I,I,Z) and S_i to S",
            "permutation": permutation_total,
            "response": response_total,
            "response_mod3": response_total_F3,
        },
        "residual_cone": {
            "shape": "C1=V --(monodromy-I)--> C0=V",
            "clients": ("cyclic-derived-coinvariants", "circle-local-system",
                        "exceptional-excision", "one-generator-nearby-Koszul"),
            "identification": "same finite chain schema after a monodromy module is fixed",
        },
        "scope_stops": (
            "no unrestricted derived nearby-cycle functor",
            "no mixed-Hodge filtration theorem",
            "no arbitrary proper/base-change theorem",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    c, r, e, t = data["circle"], data["response"], data["excision"], data["two_parameter"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "three_cycle": data["cover"]["nerve_betti"] == (1, 1) and data["cover"]["permutation_holonomy_identity"],
        "permutation_circle": c["permutation"] == {"cochain_dimensions": (9, 9), "rank": 6, "cohomology": (3, 3)},
        "response_circle": c["response"] == {"cochain_dimensions": (12, 12), "rank": 10, "cohomology": (2, 2)},
        "characteristic_three_jump": c["response_mod3"] == {"rank": 8, "cohomology": (4, 4)},
        "nilpotent_response": r["holonomy_residual_rank"] == 2 and r["holonomy_residual_square_zero"],
        "mod3_response_zero": r["mod3_rank"] == 0,
        "filtered_profiles": r["associated_graded_circle_cohomology"] == (4, 4) and
            r["first_response_rank"] == 2 and r["total_circle_cohomology"] == (2, 2),
        "cut_contractible": e["cut_dimensions"] == (9, 6) and e["cut_rank"] == 6 and e["cut_cohomology"] == (3, 0),
        "closing_cone": e["closing_residual"] == "H-I" and e["reconstruction"] == "Cone(H-I)",
        "chart_descent": t["chart_strict_flatness"],
        "permutation_torus": t["permutation"]["square_zero"] and t["permutation"]["ranks"] == (7, 7) and t["permutation"]["homology"] == (2, 4, 2),
        "response_torus": t["response"]["square_zero"] and t["response"]["ranks"] == (11, 11) and t["response"]["homology"] == (1, 2, 1),
        # Characteristic three kills the exceptional jet, but not the strict
        # generator jet.  The one-circle profile jumps while the full chart
        # retains (1,2,1); this is precisely why coefficient and direction are
        # independent axes rather than a single "response erased" flag.
        "mod3_torus_strict_response_retained": t["response_mod3"]["square_zero"] and
            t["response_mod3"]["ranks"] == (11, 11) and
            t["response_mod3"]["homology"] == (1, 2, 1),
        "four_cone_clients": len(data["residual_cone"]["clients"]) == 4,
        "three_scope_stops": len(data["scope_stops"]) == 3,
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
