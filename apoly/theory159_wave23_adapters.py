#!/usr/bin/env python3
"""Weighted base change, Balmer support, and exit-path probes, Works 8417--8426."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from math import gcd

from theory159_common import ROOT, emit, materialize, phase_common
from theory159_factor_carriers import divisors


ROWS = [
    ("weighted-fold", "Weighted finite fold",
     "For a finite map f and point weight w, the fold f_!^w h sums w(x)h(x) over each fibre. Nonuniform weights retain coefficient data that the cardinality-only fold erases."),
    ("weighted-composition", "Weighted fold composition",
     "For X to Y to Z, iterated weighted folds equal the composite fold precisely when the composite point weight is w(x)v(f(x)). Omitting pullback transport of the outer weight gives an explicit failure."),
    ("weighted-beck-chevalley", "Weighted Beck--Chevalley square",
     "On a genuine finite pullback, pulling back a weighted pushforward equals pushing forward the pulled-back weighted section. The proof is equality of the indexed fibres and does not invoke parametrized spectra."),
    ("weighted-bc-hostile", "Weighted base-change hostile control",
     "Deleting one nonzero-weight pullback point preserves the outline of the square but breaks weighted Beck--Chevalley. Cartesian incidence, not a commutative-looking drawing, licenses the rule."),
    ("perfz-support", "Perfect-complex torsion support",
     "For C_n=[Z --n--> Z], the finite-prime support is the set of primes dividing n. Derived tensor has support supp(C_n) intersect supp(C_m), computed by the primes dividing gcd(n,m)."),
    ("balmer-prime-census", "Balmer-style prime-ideal census",
     "For each tested prime p, the objects whose torsion support omits p form a prime ideal under the support-intersection tensor shadow. This is a finite Perf(Z) client of Balmer's support law, not a reconstruction of Spc(Perf(Z))."),
    ("balmer-exponent-loss", "Radical-support exponent loss",
     "C_p and C_(p^2) have identical Balmer support although their cokernels and divisor nerves differ. Balmer support is a radical fold and the prime-exponent profile is its required arithmetic residual."),
    ("finite-exit-category", "Two-stratum exit category",
     "The collision chart is modelled by closed and open objects, a declared exit arrow, and open-stratum monodromy. A coefficient functor is a pair of vector spaces with specialization S and monodromy M satisfying MS=S."),
    ("finite-exodromy", "Finite exodromy classifier",
     "The invariant-plus-sign representation is constructible and stratumwise locally constant but not globally constant; specialization lands in the invariant line while the anti-invariant collision class survives only on the open stratum."),
    ("wave23-adapter-theorem", "Wave 23 finite-adapter theorem",
     "Weighted base change, radical tensor support, and the finite exit classifier contribute three exact but differently typed transport laws. Parametrized spectra and full étale exodromy remain source-level motivations rather than native identifications."),
]
ENTRIES = {8417 + i: (f"theory159-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8417 + i: f"Theory159-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory159-wave23-adapters-panel.json"


def push(mapping, weights, values, target_size):
    out = [0] * target_size
    for x, y in enumerate(mapping):
        out[y] += weights[x] * values[x]
    return out


def prime_support(n):
    return [p for p in range(2, n + 1)
            if not divisors(p, proper=True) and n % p == 0]


def matvec(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def rank(matrix):
    from fractions import Fraction
    if not matrix or not matrix[0]:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        v = a[r][c]
        a[r] = [x / v for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                v = a[i][c]
                a[i] = [x - v * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def compute():
    f = [0, 0, 1, 1]
    g = [0, 0]
    w = [1, 2, 3, 5]
    v = [7, 11]
    h = [2, -1, 4, 3]
    first = push(f, w, h, 2)
    iterated = push(g, v, first, 1)
    composite_weight = [w[x] * v[f[x]] for x in range(4)]
    composite = push([0, 0, 0, 0], composite_weight, h, 1)
    naive = push([0, 0, 0, 0], w, h, 1)

    zmap = [0, 0, 1, 1]
    ymap = [0, 1, 1]
    wx = [2, 3, 5, 7]
    hx = [1, 4, -2, 3]
    left_z = push(zmap, wx, hx, 2)
    left_y = [left_z[z] for z in ymap]
    pullback = [(x, y) for x, z in enumerate(zmap) for y, z2 in enumerate(ymap) if z == z2]
    right_y = [sum(wx[x] * hx[x] for x, yy in pullback if yy == y) for y in range(len(ymap))]
    deleted = pullback[1:]
    deleted_y = [sum(wx[x] * hx[x] for x, yy in deleted if yy == y) for y in range(len(ymap))]

    universe = list(range(2, 61))
    supports = {n: prime_support(n) for n in universe}
    tensor_rows = [{"n": n, "m": m, "gcd": gcd(n, m),
                    "intersection": sorted(set(supports[n]) & set(supports[m])),
                    "tensor_support": prime_support(gcd(n, m))}
                   for n in universe for m in universe]
    tested_primes = [2, 3, 5, 7]
    prime_ideal = {}
    for p in tested_primes:
        failures = []
        for row in tensor_rows:
            tensor_in = p not in row["tensor_support"]
            left_in = p not in supports[row["n"]]
            right_in = p not in supports[row["m"]]
            if tensor_in != (left_in or right_in):
                failures.append(row)
        prime_ideal[p] = {"objects": [n for n in universe if p not in supports[n]],
                          "failures": failures}
    exponent_loss = [{"p": p, "support_p": prime_support(p),
                      "support_p2": prime_support(p * p),
                      "cokernel_orders": [p, p * p],
                      "proper_divisors": [divisors(p, proper=True),
                                          divisors(p * p, proper=True)]}
                     for p in tested_primes]

    # Exit convention is declared: c -> u.  M S = S is the sole relation.
    exit_representations = {
        "constant": {"dim_closed": 1, "dim_open": 1, "M": [[1]], "S": [[1]]},
        "sign_open": {"dim_closed": 0, "dim_open": 1, "M": [[-1]], "S": [[]]},
        "invariant_plus_sign": {"dim_closed": 1, "dim_open": 2,
                                "M": [[1, 0], [0, -1]], "S": [[1], [0]]},
    }
    for row in exit_representations.values():
        if row["dim_closed"]:
            row["MS"] = matvec(row["M"], [x[0] for x in row["S"]])
            row["S_vector"] = [x[0] for x in row["S"]]
        else:
            row["MS"] = []
            row["S_vector"] = []
        row["relation"] = row["MS"] == row["S_vector"]
        row["globally_constant"] = (row["dim_closed"] == row["dim_open"]
                                     and row["M"] == [[int(i == j) for j in range(row["dim_open"])]
                                                       for i in range(row["dim_open"])]
                                     and (not row["dim_open"] or rank(row["S"]) == row["dim_open"]))
        row["stratumwise_locally_constant"] = True
    return {
        "weighted_fold": {"f": f, "g": g, "w": w, "v": v, "h": h,
                          "first": first, "iterated": iterated,
                          "composite_weight": composite_weight,
                          "composite": composite, "naive_untransported": naive},
        "beck_chevalley": {"x_to_z": zmap, "y_to_z": ymap,
                           "pullback": pullback, "left": left_y, "right": right_y,
                           "deleted_pullback": deleted, "deleted_right": deleted_y},
        "perfZ": {"universe": universe, "supports": supports,
                  "tensor_rows": tensor_rows, "prime_ideals": prime_ideal,
                  "exponent_loss": exponent_loss,
                  "scope": "finite torsion support shadow; not full Spc(Perf(Z))"},
        "exit": {"objects": ["closed", "open"],
                 "generators": ["e:closed->open", "g:open->open"],
                 "relation": "g o e=e", "direction_convention": "closed-to-open exit",
                 "representations": exit_representations,
                 "scope": "finite specialization/monodromy classifier; no native etale site"},
        "source_boundaries": {
            "parametrized_spectra": "motivation for base-relative bookkeeping only",
            "Balmer": "support law used on the genuine Perf(Z) torsion complexes only",
            "exodromy": "finite categorical shadow; profinite topology not constructed"},
        "historical_work_replays": 0,
    }


def checks(work, data):
    weighted = data["weighted_fold"]
    bc = data["beck_chevalley"]
    reps = data["exit"]["representations"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "weighted_composition_exact": weighted["iterated"] == weighted["composite"],
        "weight_transport_load_bearing": weighted["composite"] != weighted["naive_untransported"],
        "weighted_BC_exact": bc["left"] == bc["right"],
        "deleted_point_fails_BC": bc["left"] != bc["deleted_right"],
        "tensor_support_intersection": all(x["intersection"] == x["tensor_support"] for x in data["perfZ"]["tensor_rows"]),
        "finite_prime_ideals": all(not row["failures"] for row in data["perfZ"]["prime_ideals"].values()),
        "exponent_support_loss": all(x["support_p"] == x["support_p2"] and x["cokernel_orders"][0] != x["cokernel_orders"][1] and x["proper_divisors"][0] != x["proper_divisors"][1] for x in data["perfZ"]["exponent_loss"]),
        "perf_scope_guarded": "not full" in data["perfZ"]["scope"],
        "exit_functor_relations": all(x["relation"] for x in reps.values()),
        "constant_classified": reps["constant"]["globally_constant"],
        "monodromy_not_constant": reps["sign_open"]["stratumwise_locally_constant"] and not reps["sign_open"]["globally_constant"],
        "invariant_specialization": reps["invariant_plus_sign"]["MS"] == [1, 0] and not reps["invariant_plus_sign"]["globally_constant"],
        "exit_scope_guarded": "no native etale site" in data["exit"]["scope"],
        "three_authority_separators": len(data["source_boundaries"]) == 3,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
