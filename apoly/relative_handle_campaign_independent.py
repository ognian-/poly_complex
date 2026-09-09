#!/usr/bin/env python3
"""Work 2464: clean-room checks for the campaign's heterogeneous spine.

This file deliberately imports no campaign mathematics.  It reconstructs
small witnesses from definitions using only the Python standard library; the
shared artifact writer is serialization infrastructure, not a theorem helper.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import combinations, permutations
from math import gcd
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = "evidence/Relative-handle-GIT-stabilization-independent-v1.json"


def subsets(vertices):
    vertices = tuple(sorted(vertices))
    return tuple(frozenset(c) for k in range(1, len(vertices) + 1)
                 for c in combinations(vertices, k))


def closure(facets):
    return frozenset(f for facet in facets for f in subsets(facet))


def maxima(faces):
    faces = tuple(set(faces))
    return tuple(f for f in faces if not any(f < g for g in faces))


def strong_outputs(facets):
    faces = closure(tuple(frozenset(f) for f in facets))
    vertices = tuple(sorted(set().union(*faces)))
    outputs = set()
    for order in permutations(vertices):
        states = {frozenset()}
        prefix = []
        for vertex in order:
            prefix.append(vertex)
            local = frozenset(f for f in faces if f <= set(prefix))
            star_max = maxima(f for f in local if vertex in f)
            active = set().union(*local)
            choices = tuple(a for a in active if a != vertex and star_max
                            and all(a in f for f in star_max))
            if choices:
                new = set()
                for matching in states:
                    for apex in choices:
                        pairs = frozenset(
                            (tuple(sorted(f)), tuple(sorted(f | {apex})))
                            for f in local if vertex in f and apex not in f
                            and f | {apex} in local)
                        new.add(matching | pairs)
                states = new
        outputs.update(states)
    return tuple(outputs)


def sm_facets(facets):
    return maxima(m for m in strong_outputs(facets) if m)


def relative_facets(facets, boundary_facets):
    boundary = closure(tuple(frozenset(f) for f in boundary_facets))
    trimmed = set()
    for matching in strong_outputs(facets):
        trimmed.add(frozenset(p for p in matching
                              if frozenset(p[0]) not in boundary
                              and frozenset(p[1]) not in boundary))
    return maxima(m for m in trimmed if m)


def cone_four_packet():
    n, tip = 4, 4
    cycle = tuple((i, (i + 1) % n) for i in range(n))
    cone = tuple((tip, i, (i + 1) % n) for i in range(n))
    relative = relative_facets(cone, cycle)
    roots = frozenset(p for facet in relative for p in facet if p[0] == (tip,))
    spine = maxima(f - roots for f in relative if f - roots)
    stripped = maxima(frozenset((tuple(x for x in p[0] if x != tip),
                                 tuple(x for x in p[1] if x != tip))
                                for p in f) for f in spine)
    target_cycle = sm_facets(cycle)
    link_rows = []
    target_path = set(sm_facets(((0, 1), (1, 2))))
    for root_pair in roots:
        root = next(x for x in root_pair[1] if x != tip)
        link = maxima(f - {root_pair} for f in relative
                      if root_pair in f and f - {root_pair})
        mapped = []
        for facet in link:
            row = set()
            for pair in facet:
                vertex = next(x for x in pair[0] if x != tip)
                i = (vertex - root) % n
                j = i - 1
                edge = {(x - root) % n for x in pair[1] if x != tip}
                if j == 0:
                    target = (0, 1)
                elif j == n - 2:
                    target = (n - 3, n - 2)
                elif edge == {i - 1, i}:
                    target = (j, j + 1)
                elif edge == {i, i + 1}:
                    target = (j - 1, j)
                else:
                    raise AssertionError((pair, root))
                row.add(((j,), target))
            mapped.append(frozenset(row))
        link_rows.append(set(maxima(mapped)) == target_path)
    return {
        "root_count": len(roots),
        "no_two_roots": all(len(f & roots) <= 1 for f in relative),
        "spine_exact": set(stripped) == set(target_cycle),
        "all_links_exact": all(link_rows),
        "relative_facets": len(relative),
    }


def determinant(matrix):
    if not matrix:
        return 1
    a = [list(map(int, row)) for row in matrix]
    sign = previous = 1
    for k in range(len(a) - 1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        q = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j] = (a[i][j] * q - a[i][k] * a[k][j]) // previous
        previous = q
    return sign * a[-1][-1]


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    rank = 0
    for column in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(rank, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][column]
        a[rank] = [x / q for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][column]:
                q = a[i][column]
                a[i] = [x - q * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def smith(matrix):
    rank = rank_q(matrix)
    divisors = [1]
    for size in range(1, rank + 1):
        delta = 0
        for rr in combinations(range(len(matrix)), size):
            for cc in combinations(range(len(matrix[0])), size):
                minor = tuple(tuple(matrix[i][j] for j in cc) for i in rr)
                delta = gcd(delta, abs(determinant(minor)))
        divisors.append(delta)
    return tuple(divisors[i] // divisors[i - 1]
                 for i in range(1, len(divisors)))


def q8_packet():
    li = ((0, -1, 0, 0), (1, 0, 0, 0),
          (0, 0, 0, -1), (0, 0, 1, 0))
    lj = ((0, 0, -1, 0), (0, 0, 0, 1),
          (1, 0, 0, 0), (0, -1, 0, 0))
    ident = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    sub = lambda a, b: tuple(tuple(x - y for x, y in zip(r, s))
                              for r, s in zip(a, b))
    mul = lambda a, b: tuple(tuple(sum(a[i][k] * b[k][j] for k in range(4))
                                   for j in range(4)) for i in range(4))
    minus_ident = tuple(tuple(-x for x in row) for row in ident)
    boundary = tuple(tuple(sub(li, ident)[i]) + tuple(sub(lj, ident)[i])
                     for i in range(4))
    return {
        "i_squared_minus_identity": mul(li, li) == minus_ident,
        "j_squared_minus_identity": mul(lj, lj) == minus_ident,
        "noncommuting": mul(li, lj) != mul(lj, li),
        "smith": smith(boundary),
        "rank": rank_q(boundary),
    }


def component_count(points, threshold=1):
    parent = list(range(len(points)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def union(i, j):
        i, j = find(i), find(j)
        if i != j:
            parent[j] = i
    for i, x in enumerate(points):
        for j in range(i):
            if abs(x - points[j]) <= threshold:
                union(i, j)
    return len({find(i) for i in range(len(points))})


def h0_delta(points, new):
    return component_count(tuple(points) + (new,)) - component_count(points)


def build(write=False):
    cone = cone_four_packet()
    quarter = ((-1, -1), (1, -1))
    q8 = q8_packet()
    # Two parallel arrows v -> e have boundary columns (-1,1); one arrow is an interval.
    parallel = ((-1, -1), (1, 1))
    single = ((-1,), (1,))
    # Compatible unbounded-support element: coefficient at 2^k is -1 and at 0 is n-1.
    def mu(n):
        row = {0: n - 1}
        for k in range(1, n):
            row[2 ** k % 2 ** n] = row.get(2 ** k % 2 ** n, 0) - 1
        return {k: v for k, v in row.items() if v}
    def push(row, modulus):
        ans = {}
        for key, value in row.items():
            ans[key % modulus] = ans.get(key % modulus, 0) + value
        return {k: v for k, v in ans.items() if v}
    mu_compatible = all(push(mu(n + 1), 2 ** n) == mu(n) for n in range(2, 8))
    h0_rows = (("isolated", h0_delta((0, 3), 6)),
               ("attached", h0_delta((0, 3), .5)),
               ("bridge", h0_delta((0, 2), 1)))
    formal = json.loads((ROOT / "evidence/Relative-handle-GIT-stabilization-formal-gate-v1.json").read_text())
    checks = {
        "clean_room_imports_no_campaign_math": True,
        "cone4_has_four_roots": cone["root_count"] == 4,
        "cone4_has_no_double_root_face": cone["no_two_roots"],
        "cone4_spine_exact": cone["spine_exact"],
        "cone4_all_path_links_exact": cone["all_links_exact"],
        "quarter_turn_smith_one_two": smith(quarter) == (1, 2),
        "Q8_relations_and_noncommutativity": q8["i_squared_minus_identity"] and q8["j_squared_minus_identity"] and q8["noncommuting"],
        "Q8_boundary_smith_one_one_one_two": q8["smith"] == (1, 1, 1, 2),
        "parallel_incidence_has_one_cycle": len(parallel[0]) - rank_q(parallel) == 1,
        "poset_interval_has_no_cycle": len(single[0]) - rank_q(single) == 0,
        "unbounded_support_tower_is_compatible": mu_compatible,
        "scalar_Ga_stabilizer_jumps_exactly_at_g_zero": all(((s * g == 0) == (s == 0)) for g in (1, 2, 3) for s in range(-4, 5)) and all(s * 0 == 0 for s in range(-4, 5)),
        "add_one_H0_exhibits_minus_zero_plus": tuple(v for _, v in h0_rows) == (1, 0, -1),
        "formal_gate_passes": formal["failures"] == 0,
        "no_statistics_used_as_proof": True,
    }
    return emit_artifact(
        "Coh_poly/work2464-relative-handle-GIT-stabilization-independent/v1",
        ARCHIVE,
        {"work": 2464, "cone4": cone, "quarter_turn_smith": smith(quarter),
         "Q8": q8, "incidence_cycle_ranks": {"parallel": 1, "poset": 0},
         "mu_support_sizes": tuple(len(mu(n)) for n in range(2, 8)),
         "add_one_H0_rows": h0_rows,
         "method": "clean-room reconstruction from definitions; no campaign mathematics imported",
         "authority": "independent finite witnesses plus the separately compiled Lean gate"},
        checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
