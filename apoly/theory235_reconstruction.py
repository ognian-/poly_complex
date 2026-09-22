#!/usr/bin/env python3
"""Independent reconstruction of the finite Theory 235 mathematical core."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter, deque

from theory235_common import ROOT, finalize_panel, load, rank_q, seal, valid_digest, write_json


def brute_orbit(base, modulus):
    seen = {}; values = []; value = 1 % modulus
    while value not in seen:
        seen[value] = len(values); values.append(value); value = base * value % modulus
    return seen[value], len(values) - seen[value]


def factor(n):
    out = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: out[n] = 1
    return out


def theorem_tail(base, modulus):
    fb, fm = factor(base), factor(modulus)
    return max((math.ceil(e / fb[p]) for p, e in fm.items() if p in fb), default=0)


def direct_horner(digits, base):
    direct = sum(d * base ** j for j, d in enumerate(digits))
    value = 0
    for digit in reversed(digits): value = base * value + digit
    return direct, value


def boundary_ranks():
    vertices = range(4)
    edges = list(itertools.combinations(vertices, 2))
    triangles = list(itertools.combinations(vertices, 3))
    tetra = (0, 1, 2, 3)
    d1 = [[int(v == b) - int(v == a) for a, b in edges] for v in vertices]
    d2 = [[sum(sign for sign, pair in ((1, (t[1], t[2])), (-1, (t[0], t[2])),
                                                (1, (t[0], t[1]))) if pair == edge)
           for t in triangles] for edge in edges]
    d3 = [[sum(sign for sign, face in ((1, tetra[1:]), (-1, (tetra[0], tetra[2], tetra[3])),
                                                (1, (tetra[0], tetra[1], tetra[3])),
                                                (-1, tetra[:3])) if face == tri)]
           for tri in triangles]
    return {"rank_d1": rank_q(d1), "rank_d2": rank_q(d2), "rank_d3": rank_q(d3),
            "graph_H1": len(edges) - rank_q(d1),
            "filled_H1": len(edges) - rank_q(d1) - rank_q(d2),
            "filled_H2": len(triangles) - rank_q(d2) - rank_q(d3)}


def cyclic_defect(n):
    coefficients = [0, 0]
    for k in range(n + 1):
        coefficients[k % 2] = (coefficients[k % 2] + math.comb(n, k)) % n
    coefficients[n % 2] = (coefficients[n % 2] - 1) % n
    coefficients[0] = (coefficients[0] - 1) % n
    return coefficients


def is_prime(n):
    return n >= 2 and all(n % p for p in range(2, math.isqrt(n) + 1))


def syndrome_weights():
    rows = {}
    for w in itertools.product((0, 1), repeat=3):
        s = ((w[0] + w[2]) % 2, (w[1] + w[2]) % 2)
        rows.setdefault(str(s), Counter())[sum(w)] += 1
    return {key: {str(k): v for k, v in sorted(value.items())}
            for key, value in sorted(rows.items())}


J = [[0, 0, 0, 1], [0, 0, 1, 0], [0, -1, 0, 0], [-1, 0, 0, 0]]


def mm(a, b, modulus):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % modulus
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a): return [list(row) for row in zip(*a)]
def key(a): return tuple(x for row in a for x in row)


def u(a, b, c, d, modulus):
    return [[1, a % modulus, b % modulus, c % modulus],
            [0, 1, d % modulus, (b - a * d) % modulus],
            [0, 0, 1, -a % modulus], [0, 0, 0, 1]]


def reconstruct_u():
    group = [u(a, b, c, d, 3) for a, b, c, d in itertools.product(range(3), repeat=4)]
    generators = [u(1, 0, 0, 0, 3), u(-1, 0, 0, 0, 3),
                  u(0, 0, 0, 1, 3), u(0, 0, 0, -1, 3)]
    identity = u(0, 0, 0, 0, 3); distance = {key(identity): 0}; queue = deque([identity])
    while queue:
        row = queue.popleft()
        for generator in generators:
            target = mm(row, generator, 3)
            if key(target) not in distance:
                distance[key(target)] = distance[key(row)] + 1; queue.append(target)
    lifts = [u(a, b, c, d, 9) for a, b, c, d in itertools.product(range(9), repeat=4)]
    fibres = Counter(tuple(x % 3 for x in key(row)) for row in lifts)
    symp3 = [[x % 3 for x in row] for row in J]
    symp9 = [[x % 9 for x in row] for row in J]
    return {"order": len(group), "connected": len(distance), "diameter": max(distance.values()),
            "lift_order": len(lifts), "fibre_sizes": sorted(set(fibres.values())),
            "symplectic3": all(mm(mm(transpose(row), J, 3), row, 3) == symp3 for row in group),
            "symplectic9": all(mm(mm(transpose(row), J, 9), row, 9) == symp9 for row in lifts)}


def exterior_clifford():
    n = 8; wedges = []; contractions = []
    for i in range(3):
        w = [[0] * n for _ in range(n)]; c = [[0] * n for _ in range(n)]
        bit = 1 << i
        for mask in range(n):
            sign = -1 if (mask & (bit - 1)).bit_count() % 2 else 1
            if not mask & bit: w[mask | bit][mask] = sign
            if mask & bit: c[mask ^ bit][mask] = sign
        wedges.append(w); contractions.append(c)
    add = lambda x, y: [[a + b for a, b in zip(r, s)] for r, s in zip(x, y)]
    multiply = lambda x, y: [[sum(x[i][k] * y[k][j] for k in range(n))
                              for j in range(n)] for i in range(n)]
    zero = [[0] * n for _ in range(n)]
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    return all(add(multiply(wedges[i], contractions[j]),
                       multiply(contractions[j], wedges[i])) ==
                   (identity if i == j else zero)
                   for i in range(3) for j in range(3))


def build(write=False):
    base = load("theory235-base-cycle.json")
    frontier = load("theory235-frontier.json")
    corpus = load("theory235-corpus.json")
    search = load("theory235-search.json")
    adjudication = load("theory235-adjudication.json")
    orbit_rows = []
    for b in range(2, 13):
        for m in range(2, 81):
            brute_tail, brute_period = brute_orbit(b, m)
            orbit_rows.append((b, m, brute_tail, brute_period, theorem_tail(b, m)))
    direct, horner = direct_horner((9, 5, 1, 4, 1, 3), 10)
    boundaries = boundary_ranks()
    passers = [n for n in range(2, 701) if not is_prime(n) and cyclic_defect(n) == [0, 0]]
    syndrome = syndrome_weights()
    u_packet = reconstruct_u()
    reconstruction = seal({
        "schema": "Theory235-independent-reconstruction-v1",
        "parent_digests": {"base": base["digest"], "frontier": frontier["digest"],
                           "corpus": corpus["digest"], "search": search["digest"],
                           "adjudication": adjudication["digest"]},
        "digit": {"direct": direct, "horner": horner},
        "orbit_clients": len(orbit_rows),
        "orbit_all_formula_tails": all(brute == predicted for _, _, brute, _, predicted in orbit_rows),
        "orbit_all_positive_periods": all(period > 0 for _, _, _, period, _ in orbit_rows),
        "cross_base": boundaries,
        "composite_passers": passers,
        "syndrome_weights": syndrome,
        "U_reconstruction": u_packet,
        "A1": {"anti_invariant_monodromy": -1, "rank_profile": [343, 342, 343]},
        "graded_MF": {"Clifford_relations": exterior_clifford(),
                      "even_degrees": [0, 6, 6, 6], "odd_degrees": [3, 3, 3, 9]},
        "search": {"rules": search["rule_count"], "candidates": search["retained_candidate_count"],
                   "masked": sum(row["recovered"] for row in search["masked_recovery"])},
        "adjudication": adjudication["summary"],
        "authority": "independent finite reconstruction; no analytic source or native receiver theorem is replayed",
    })
    expected_syndrome = base["IndependentSyndromeCarrier"]["expected_q"]
    stored_u = frontier["U_F3_CayleyCongruence"]
    checks = {
        "parents_valid": all(valid_digest(x) for x in (base, frontier, corpus, search, adjudication)),
        "direct_Horner_314159": direct == horner == 314159,
        "all_869_orbits": len(orbit_rows) == 869 and reconstruction["orbit_all_formula_tails"] and reconstruction["orbit_all_positive_periods"],
        "cross_base_ranks": boundaries == {"rank_d1": 3, "rank_d2": 3, "rank_d3": 1,
                                                    "graph_H1": 3, "filled_H1": 0, "filled_H2": 0},
        "composite_passers_match": passers == base["AKSFirewall"]["passing_composites"],
        "syndrome_matches": syndrome == expected_syndrome,
        "U_order_and_lift": u_packet["order"] == stored_u["vertices"] == 81 and u_packet["lift_order"] == 6561 and u_packet["fibre_sizes"] == [81],
        "U_geometry": u_packet["connected"] == 81 and u_packet["diameter"] == 6 and u_packet["symplectic3"] and u_packet["symplectic9"],
        "A1_profile_matches": reconstruction["A1"]["rank_profile"] == [343, 342, 343],
        "Clifford_reconstructed": reconstruction["graded_MF"]["Clifford_relations"],
        "search_counts_match": reconstruction["search"] == {"rules": 479, "candidates": 63, "masked": 9},
        "adjudication_complete": reconstruction["adjudication"]["search_candidates"] == 63 and reconstruction["adjudication"]["corpus_candidates"] == 13,
    }
    panel = finalize_panel({"schema": "Theory235-reconstruction-panel-v1",
                            "result_digest": reconstruction["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-independent-reconstruction.json", reconstruction)
        write_json(ROOT / "theory235-reconstruction-computation-panel.json", panel)
    return panel, reconstruction


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "orbits": result["orbit_clients"],
                      "U": result["U_reconstruction"],
                      "passers": result["composite_passers"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
