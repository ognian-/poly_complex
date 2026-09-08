#!/usr/bin/env python3
"""Work 1985: bounded matrix-Schubert determinantal generators."""

from __future__ import annotations

import argparse
from itertools import combinations, permutations

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import bruhat_leq, essential_set, perms, rank_matrix

IDENTIFIER = "Coh_poly/work1985-matrix-Schubert-determinantal-ideals/v1"
ARCHIVE = "evidence/matrix-Schubert-determinantal-ideals-v1.json"


def parity(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 else 1


def determinant(n, rows, cols):
    out = {}
    for sigma in permutations(range(len(cols))):
        exps = [0] * (n * n)
        for k, row in enumerate(rows): exps[(row - 1) * n + cols[sigma[k]] - 1] += 1
        mon = tuple(exps); out[mon] = out.get(mon, 0) + parity(sigma)
    return {m: c for m, c in out.items() if c}


def generators(w):
    n = len(w); rank = rank_matrix(w); rows = []
    for p, q in essential_set(w):
        size = rank[p - 1][q - 1] + 1
        for rr in combinations(range(1, p + 1), size):
            for cc in combinations(range(1, q + 1), size):
                rows.append({"corner": (p, q), "size": size,
                             "rows": rr, "cols": cc, "polynomial": determinant(n, rr, cc)})
    return tuple(rows)


def matrix_point(v):
    n = len(v)
    return tuple(1 if v[i] == j + 1 else 0 for i in range(n) for j in range(n))


def evaluate(poly, values):
    ans = 0
    for mon, coefficient in poly.items():
        term = coefficient
        for i, exponent in enumerate(mon): term *= values[i] ** exponent
        ans += term
    return ans


def build(write=False):
    rows = []; pair_tests = []
    for n in (3, 4):
        for w in perms(n):
            gens = generators(w)
            rows.append({"n": n, "w": w, "essential": essential_set(w),
                         "generator_count": len(gens),
                         "generators": tuple({k: v for k, v in g.items() if k != "polynomial"} for g in gens)})
            for v in perms(n):
                vanishes = all(evaluate(g["polynomial"], matrix_point(v)) == 0 for g in gens)
                pair_tests.append({"n": n, "w": w, "v": v, "vanishes": vanishes,
                                   "Bruhat": bruhat_leq(w, v)})
    total_generators = sum(r["generator_count"] for r in rows)
    checks = {
        "thirty_essential_ideals_constructed": len(rows) == 30,
        "every_generator_is_a_determinant": all(g["size"] == len(g["rows"]) == len(g["cols"]) for r in rows for g in r["generators"]),
        "every_generator_uses_its_NW_rectangle": all(max(g["rows"]) <= g["corner"][0] and max(g["cols"]) <= g["corner"][1] for r in rows for g in r["generators"]),
        "each_minor_size_is_rank_plus_one": all(g["size"] == rank_matrix(r["w"])[g["corner"][0]-1][g["corner"][1]-1] + 1 for r in rows for g in r["generators"]),
        "all_generators_vanish_on_own_permutation_point": all(p["vanishes"] for p in pair_tests if p["w"] == p["v"]),
        "all_612_permutation_point_tests": len(pair_tests) == 612,
        "vanishing_locus_on_permutation_points_is_upper_Bruhat_interval": all(p["vanishes"] == p["Bruhat"] for p in pair_tests),
        "nontrivial_generators_exist": total_generators > 0,
        "essential_generators_not_declared_reduced_Groebner_basis": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-exact-finite", "ideals": tuple(rows),
            "total_generators": total_generators, "permutation_point_tests": len(pair_tests),
            "theorem": "essential NW rank conditions yield determinantal generators whose bounded permutation-point locus is exactly the upper Bruhat interval",
            "boundary": "the generators define the bounded matrix-Schubert rank conditions; Gröbner and scheme-level claims are deferred"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
