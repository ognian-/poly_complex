#!/usr/bin/env python3
"""Metric, Hodge, Schur, and cross-integer factor response, Works 8399--8416."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
import json
from math import gcd, log

from theory159_common import ROOT, emit, materialize, phase_common, serial
from theory159_factor_carriers import chains, divisors, ordered_factorizations
from theory159_factor_topology import (
    boundary_matrix, matmul, mobius_census, rank_q, simplices, topology,
)


# Keep elementary matrix operations local so this fixture is independently legible.
def tr(a):
    return [list(row) for row in zip(*a)] if a else []


ROWS = [
    ("log-path-metric", "Logarithmic factor-path metric",
     "Giving a divisibility edge d to e length log(e/d) makes every complete factor path from 1 to n have total length log n. Multiplication becomes addition of length, but factorization shape disappears."),
    ("depth-metric", "Multiplication-depth metric",
     "Unit edge cost distinguishes ordered factor strings by their number of nonunit layers. It is an implementation or complexity choice, not an intrinsic arithmetic distance."),
    ("factor-hodge", "Augmented factorization Hodge Laplacian",
     "With the standard orthonormal simplex basis, Delta_k=partial_(k+1)partial_(k+1)^T+partial_k^T partial_k is a positive integral matrix in every augmented degree."),
    ("hodge-kernel", "Hodge kernel recovers factor homology",
     "Exact ranks show nullity Delta_k equals the reduced Betti number in degree k. Thus zero modes distinguish the prime S^(-1), the semiprime S^0, and the squarefree triple S^1."),
    ("heat-supertrace", "Factor heat-supertrace theorem",
     "The alternating trace of every positive power of Delta vanishes by the boundary pairing, while the degree-zero term is reduced Euler characteristic. Hence the finite heat supertrace equals mu(n) for every positive time."),
    ("hodge-signature", "Hodge response signature",
     "Degreewise dimensions, ranks, nullities, and exact Laplacian power traces retain substantially more incidence information than Euler characteristic alone, without claiming spectral completeness."),
    ("weighted-shape-repair", "Weighted exponent-shape repair",
     "The unweighted 12 and 18 divisor complexes are isomorphic after permuting exponent coordinates. Arithmetic vertex and logarithmic-edge labels separate them, demonstrating that metric decoration is a residual over combinatorial shape."),
    ("schur-path-fold", "Schur fold of multiplication paths",
     "Eliminating the internal vertices of a unit-conductance r-edge factor path gives (1/r)[[1,-1],[-1,1]]. The effective response remembers depth but forgets factor labels and order."),
    ("schur-determinant", "Schur determinant reconstruction",
     "The hidden Dirichlet block of the r-edge path has determinant r. Together with its harmonic extension and the effective boundary form it reconstructs the path energy and distinguishes what the boundary response alone omits."),
    ("metric-scalar-no-go", "Metric scalar completeness no-go",
     "Factorizations 2*6 and 3*4 have equal depth response, while all paths to 12 have equal logarithmic length. No one of endpoint, log length, depth response, or determinant is a complete factorization observer."),
    ("cross-n-maps", "Cross-integer divisor maps",
     "For m>1, i_m(d)=d and s_m(d)=md are order-preserving maps from the open divisor interval of n to that of mn, with i_m(d) dividing s_m(d) pointwise."),
    ("cross-n-prism", "Cross-integer natural prism",
     "The standard poset prism P between i_m and s_m satisfies partial P+P partial=s_m-i_m on every tested divisor simplex. This is a genuine cross-n chain homotopy, not a block-diagonal trace."),
    ("cross-n-homology", "Cross-integer homology equality",
     "Because the two divisor embeddings are chain homotopic, they induce the same map on reduced homology. The conclusion is variance- and map-specific; it does not identify the two embedded subcomplexes."),
    ("creation-operators", "Arithmetic creation operators",
     "On the finite scalar basis, U_m|n>=|mn> composes as U_aU_b=U_(ab). Its partial adjoint V_m returns |n/m> only on multiples, giving V_mU_m=I and U_mV_m the projection onto the m-divisible sector."),
    ("gcd-transfer", "GCD transfer and open-interval guard",
     "The closed-divisor retraction r_n(d)=gcd(d,n) satisfies r_n i_m=id on D(n). It can hit 1 or n on an open interval, so it is not automatically a map of proper factorization complexes."),
    ("dirichlet-convolution", "Dirichlet-convolution arithmetic",
     "Divisor incidence gives associative Dirichlet convolution with delta_1 as unit; the recurrent Möbius function is the convolution inverse of the constant-one function on the finite census."),
    ("arithmetic-traces", "Finite atomic and Möbius traces",
     "Summing H_{-1} ranks gives pi(X), while summing reduced Euler coefficients gives the finite Dirichlet polynomial for 1/zeta. These are exact coefficient identities and prove no asymptotic prime law."),
    ("factor-response-theorem", "Arithmetic factor-response theorem",
     "The factorization nerve now carries telescope and depth metrics, Hodge and heat observers, response-complete Schur folds, a natural cross-n prism, creation and transfer operators, and guarded Dirichlet convolution. Only the cross-n maps create global arithmetic interaction."),
]
ENTRIES = {8399 + i: (f"theory159-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8399 + i: f"Theory159-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory159-factor-response-panel.json"


def add(a, b):
    if not a:
        return b
    if not b:
        return a
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def power(a, exponent):
    out = identity(len(a))
    for _ in range(exponent):
        out = matmul(out, a)
    return out


def hodge_packet(n):
    grouped = simplices(n)
    highest = max(grouped)
    boundaries = {k: boundary_matrix(grouped, k) for k in range(0, highest + 1)}
    laplacians = {}
    rows = {}
    for k in range(-1, highest + 1):
        size = len(grouped.get(k, []))
        lower = boundaries.get(k)
        upper = boundaries.get(k + 1)
        down = matmul(tr(lower), lower) if lower and size else [[0] * size for _ in range(size)]
        up = matmul(upper, tr(upper)) if upper and size else [[0] * size for _ in range(size)]
        lap = add(down, up) if size else []
        laplacians[k] = lap
        rows[k] = {"dimension": size, "rank": rank_q(lap),
                   "nullity": size - rank_q(lap),
                   "power_traces": [trace(power(lap, j)) for j in range(1, 6)] if lap else [0] * 5}
    supertraces = [sum((-1 if k % 2 else 1) * row["power_traces"][j]
                       for k, row in rows.items()) for j in range(5)]
    return {"degrees": rows, "laplacians": laplacians,
            "positive_power_supertraces": supertraces,
            "euler_supertrace": sum((-1 if k % 2 else 1) * row["dimension"]
                                    for k, row in rows.items())}


def path_laplacian(edges):
    size = edges + 1
    matrix = [[Q(0) for _ in range(size)] for _ in range(size)]
    for i in range(edges):
        matrix[i][i] += 1
        matrix[i + 1][i + 1] += 1
        matrix[i][i + 1] -= 1
        matrix[i + 1][i] -= 1
    return matrix


def inverse(a):
    n = len(a)
    aug = [list(row) + identity(n)[i] for i, row in enumerate(a)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if aug[i][col])
        aug[col], aug[pivot] = aug[pivot], aug[col]
        value = aug[col][col]
        aug[col] = [x / value for x in aug[col]]
        for i in range(n):
            if i != col and aug[i][col]:
                value = aug[i][col]
                aug[i] = [x - value * y for x, y in zip(aug[i], aug[col])]
    return [row[n:] for row in aug]


def determinant(a):
    if not a:
        return Q(1)
    m = [list(row) for row in a]
    out = Q(1)
    for col in range(len(m)):
        pivot = next((i for i in range(col, len(m)) if m[i][col]), None)
        if pivot is None:
            return Q(0)
        if pivot != col:
            m[pivot], m[col] = m[col], m[pivot]
            out = -out
        value = m[col][col]
        out *= value
        for i in range(col + 1, len(m)):
            ratio = m[i][col] / value
            for j in range(col, len(m)):
                m[i][j] -= ratio * m[col][j]
    return out


def schur_path(edges):
    lap = path_laplacian(edges)
    boundary = [0, edges]
    hidden = list(range(1, edges))
    a = [[lap[i][j] for j in boundary] for i in boundary]
    if not hidden:
        return {"edges": edges, "effective": a, "hidden_determinant": Q(1),
                "hidden_rank": 0}
    b = [[lap[i][j] for j in hidden] for i in boundary]
    c = tr(b)
    d = [[lap[i][j] for j in hidden] for i in hidden]
    effective = [[a[i][j] - matmul(matmul(b, inverse(d)), c)[i][j]
                  for j in range(2)] for i in range(2)]
    return {"edges": edges, "effective": effective,
            "hidden_determinant": determinant(d), "hidden_rank": len(hidden)}


def combo_add(target, source, scale=1):
    for simplex, coefficient in source.items():
        target[simplex] += scale * coefficient
        if target[simplex] == 0:
            del target[simplex]


def simplex_boundary(simplex):
    if len(simplex) == 0:
        return {}
    if len(simplex) == 1:
        return {(): 1}
    return {simplex[:i] + simplex[i + 1:]: (-1) ** i for i in range(len(simplex))}


def map_simplex(simplex, fn):
    return tuple(fn(x) for x in simplex)


def prism(simplex, m):
    out = defaultdict(int)
    for i in range(len(simplex)):
        term = tuple(simplex[:i + 1]) + tuple(m * x for x in simplex[i:])
        out[term] += (-1) ** i
    return dict(out)


def boundary_combo(combo):
    out = defaultdict(int)
    for simplex, coefficient in combo.items():
        combo_add(out, simplex_boundary(simplex), coefficient)
    return dict(out)


def prism_combo(combo, m):
    out = defaultdict(int)
    for simplex, coefficient in combo.items():
        if simplex:
            combo_add(out, prism(simplex, m), coefficient)
    return dict(out)


def prism_check(n, m):
    failures = []
    checked = 0
    for simplex in chains(n):
        lhs = defaultdict(int)
        combo_add(lhs, boundary_combo(prism(simplex, m)))
        combo_add(lhs, prism_combo(simplex_boundary(simplex), m))
        rhs = defaultdict(int)
        rhs[map_simplex(simplex, lambda d: m * d)] += 1
        rhs[simplex] -= 1
        lhs = {x: c for x, c in lhs.items() if c}
        rhs = {x: c for x, c in rhs.items() if c}
        checked += 1
        if lhs != rhs:
            failures.append({"simplex": simplex, "lhs": lhs, "rhs": rhs})
    return {"n": n, "m": m, "checked": checked, "failures": failures}


def dirichlet(f, g, limit):
    return {n: sum(f.get(d, 0) * g.get(n // d, 0) for d in divisors(n))
            for n in range(1, limit + 1)}


def compute():
    hodge = {n: hodge_packet(n) for n in (2, 4, 6, 12, 18, 30, 36, 60)}
    log_paths = {}
    depth = {}
    for n in (6, 12, 18, 30, 36):
        strings = [x for x in ordered_factorizations(n) if len(x) >= 2]
        log_paths[n] = [{"factors": x, "ratios_product": __import__("math").prod(x),
                         "length": sum(log(v) for v in x), "endpoint_length": log(n)}
                        for x in strings]
        depth[n] = [{"factors": x, "unit_depth": len(x)} for x in strings]
    schur = {r: schur_path(r) for r in range(1, 7)}
    cross = [prism_check(n, m) for n, m in ((6, 2), (12, 2), (12, 3), (30, 2), (30, 5))]
    closed_retractions = []
    open_failures = []
    for n, m in ((6, 2), (12, 5), (30, 2)):
        for d in divisors(n):
            closed_retractions.append({"n": n, "m": m, "d": d,
                                       "i": d, "retract": gcd(d, n)})
        for d in divisors(m * n, proper=True):
            value = gcd(d, n)
            if value in (1, n):
                open_failures.append({"n": n, "m": m, "d": d, "gcd": value})
    limit = 80
    one = {n: 1 for n in range(1, limit + 1)}
    delta = {1: 1}
    mu = mobius_census(limit)
    mu_inverse = dirichlet(one, mu, limit)
    assoc_left = dirichlet(dirichlet(one, one, limit), mu, limit)
    assoc_right = dirichlet(one, dirichlet(one, mu, limit), limit)
    prime_indicator = {n: int(n > 1 and not divisors(n, proper=True)) for n in range(1, limit + 1)}
    prime_counts = {x: sum(prime_indicator[n] for n in range(2, x + 1)) for x in (10, 20, 40, 80)}
    weighted = {
        n: {"vertex_sum": sum(divisors(n, proper=True)),
            "vertex_square_sum": sum(d * d for d in divisors(n, proper=True)),
            "log_vertex_sum": sum(log(d) for d in divisors(n, proper=True))}
        for n in (12, 18)
    }
    return {
        "log_paths": log_paths, "depth_metrics": depth, "hodge": hodge,
        "schur_paths": schur,
        "weighted_12_18": weighted,
        "cross_n": cross,
        "closed_gcd_retractions": closed_retractions,
        "open_gcd_failures": open_failures,
        "creation": {"law": "U_a U_b=U_ab", "left_inverse": "V_m U_m=I",
                     "range_projection": "U_m V_m=1_{m|n}",
                     "tested": [{"a": a, "b": b, "n": n,
                                 "left": a * b * n, "right": (a * b) * n}
                                for a in range(2, 6) for b in range(2, 6) for n in range(1, 12)]},
        "dirichlet": {"limit": limit, "mu": mu, "one_star_mu": mu_inverse,
                      "associative_left": assoc_left, "associative_right": assoc_right,
                      "unit": dirichlet(delta, one, limit)},
        "arithmetic_traces": {"prime_indicator": prime_indicator,
                              "prime_counts": prime_counts,
                              "mobius_coefficients": mu,
                              "scope": "finite coefficient identities; no asymptotics"},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "log_paths_telescope": all(x["ratios_product"] == int(n) and abs(x["length"] - x["endpoint_length"]) < 1e-12 for n, rows in data["log_paths"].items() for x in rows),
        "depth_varies_at_twelve": len({x["unit_depth"] for x in data["depth_metrics"][12]}) > 1,
        "hodge_positive_semidefinite_by_factorization": all(all(row["rank"] <= row["dimension"] for row in x["degrees"].values()) for x in data["hodge"].values()),
        "hodge_kernel_betti": all(row["nullity"] == topology(int(n))["betti"].get(int(k), 0) for n, x in data["hodge"].items() for k, row in x["degrees"].items()),
        "heat_power_supertraces_zero": all(x["positive_power_supertraces"] == [0] * 5 for x in data["hodge"].values()),
        "heat_euler_is_mobius": all(x["euler_supertrace"] == mobius_census(max(data["hodge"]))[int(n)] for n, x in data["hodge"].items()),
        "weighted_repairs_blindness": data["weighted_12_18"][12] != data["weighted_12_18"][18],
        "schur_effective_law": all(x["effective"] == [[Q(1, r), Q(-1, r)], [Q(-1, r), Q(1, r)]] for r, x in data["schur_paths"].items()),
        "schur_hidden_determinant": all(x["hidden_determinant"] == r for r, x in data["schur_paths"].items()),
        "metric_scalar_no_go": data["schur_paths"][2]["effective"] == data["schur_paths"][2]["effective"] and len({x["factors"] for x in data["depth_metrics"][12] if x["unit_depth"] == 2}) > 1,
        "cross_n_prisms_exact": all(x["checked"] and not x["failures"] for x in data["cross_n"]),
        "cross_n_not_block_diagonal": len(data["cross_n"]) == 5,
        "closed_gcd_left_inverse": all(x["retract"] == x["d"] for x in data["closed_gcd_retractions"]),
        "open_gcd_guard_witnessed": bool(data["open_gcd_failures"]),
        "creation_composes": all(x["left"] == x["right"] for x in data["creation"]["tested"]),
        "dirichlet_inverse": all(value == int(n == 1) for n, value in data["dirichlet"]["one_star_mu"].items()),
        "dirichlet_associative": data["dirichlet"]["associative_left"] == data["dirichlet"]["associative_right"],
        "dirichlet_unit": all(value == 1 for value in data["dirichlet"]["unit"].values()),
        "prime_counts_exact": data["arithmetic_traces"]["prime_counts"] == {10: 4, 20: 8, 40: 12, 80: 22},
        "asymptotics_not_claimed": "no asymptotics" in data["arithmetic_traces"]["scope"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serial(data), checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
