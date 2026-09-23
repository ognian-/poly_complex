#!/usr/bin/env python3
"""Deterministic exact small-graph native metric descent falsifier."""
from __future__ import annotations

from itertools import combinations

from theory241_common import ROOT, file_digest, seal, write_json


def distances(vertices, edges):
    vertices = tuple(vertices)
    adj = {v: set() for v in vertices}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    out = {}
    for source in vertices:
        d = {source: 0}
        queue = [source]
        for v in queue:
            for w in sorted(adj[v]):
                if w not in d:
                    d[w] = d[v] + 1
                    queue.append(w)
        out[source] = d
    return out


def connected(vertices, edges):
    return len(distances(vertices, edges)[vertices[0]]) == len(vertices)


def charts(n):
    rows = []
    for size in range(2, min(4, n) + 1):
        for vertices in combinations(range(n), size):
            possible = tuple(combinations(vertices, 2))
            for mask in range(1, 1 << len(possible)):
                edges = tuple(edge for k, edge in enumerate(possible) if mask >> k & 1)
                if connected(vertices, edges):
                    rows.append((vertices, edges, distances(vertices, edges)))
    return rows


def compatible(a, b):
    common = tuple(sorted(set(a[0]) & set(b[0])))
    if not common:
        return False
    common_edges_a = tuple(e for e in a[1] if set(e) <= set(common))
    common_edges_b = tuple(e for e in b[1] if set(e) <= set(common))
    if common_edges_a != common_edges_b:
        return False
    if not connected(common, common_edges_a):
        return False
    intrinsic = distances(common, common_edges_a)
    return all(a[2][u][v] == intrinsic[u][v] == b[2][u][v]
               for u in common for v in common)


def description(chart):
    return {"vertices": list(chart[0]), "edges": [list(e) for e in chart[1]],
            "distances": [[chart[2][u][v] for v in chart[0]] for u in chart[0]]}


def search():
    total = 0
    for n in range(3, 6):
        candidates = charts(n)
        # Cache the pairwise overlap tests. The chart triple order is a
        # canonical order on labelled chart presentations, not a claim about
        # isomorphism classes of all larger graphs.
        pair_ok = {}
        for i, j in combinations(range(len(candidates)), 2):
            pair_ok[(i, j)] = compatible(candidates[i], candidates[j])
        for i, j, k in combinations(range(len(candidates)), 3):
            if not (pair_ok[(i, j)] and pair_ok[(i, k)] and pair_ok[(j, k)]):
                continue
            selected = [candidates[h] for h in (i, j, k)]
            if set().union(*(set(c[0]) for c in selected)) != set(range(n)):
                continue
            total += 1
            union_edges = tuple(sorted(set().union(*(set(c[1]) for c in selected))))
            union_d = distances(tuple(range(n)), union_edges)
            shorter = [(a, u, v, selected[a][2][u][v], union_d[u][v])
                       for a in range(3) for u, v in combinations(selected[a][0], 2)
                       if union_d[u][v] < selected[a][2][u][v]]
            if not shorter:
                continue
            possible = set(combinations(range(n), 2)) - set(union_edges)
            admissible = 0
            for mask in range(1 << len(possible)):
                more = tuple(edge for bit, edge in enumerate(sorted(possible))
                             if mask >> bit & 1)
                global_d = distances(tuple(range(n)), union_edges + more)
                if all(global_d[u][v] == selected[a][2][u][v]
                       for a in range(3) for u, v in combinations(selected[a][0], 2)):
                    admissible += 1
            assert admissible == 0
            return {"pushout_vertices": n, "tested_valid_chart_triples": total,
                    "total_candidates_at_witness_n": len(candidates),
                    "charts": [description(c) for c in selected],
                    "pairwise_overlap_vertices": [
                        sorted(set(selected[a][0]) & set(selected[b][0]))
                        for a, b in ((0, 1), (0, 2), (1, 2))],
                    "triple_overlap_vertices": sorted(set.intersection(
                        *(set(c[0]) for c in selected))),
                    "native_union_edges": [list(e) for e in union_edges],
                    "native_union_distances": [
                        [union_d[u][v] for v in range(n)] for u in range(n)],
                    "shortened_pairs": [list(row) for row in shorter],
                    "permitted_supergraphs_preserving_all_chart_distances": admissible,
                    "all_possible_supergraphs_tested": 1 << len(possible)}
    return {"bounded_no_counterexample": True, "tested_valid_chart_triples": total}


def build(write=False):
    exact = search()
    result = seal({"schema": "Theory252-native-unit-graph-metric-descent-v1",
                   "frozen_question": "theory252-search-freeze.json",
                   "frozen_sha256": file_digest("theory252-search-freeze.json"),
                   "first_round": "theory252-search-first.json",
                   "first_round_sha256": file_digest("theory252-search-first.json"),
                   "bounds": {"unit_edge_length": 1, "max_chart_vertices": 4,
                              "max_pushout_vertices": 5},
                   "exact": exact,
                   "authority": "exact bounded finite graph witness; not unrestricted descent",
                   "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory252-metric-descent.json", result)
    return result


if __name__ == "__main__":
    row = build(True)
    print(row["digest"], row["exact"]["pushout_vertices"],
          row["exact"]["shortened_pairs"][:2])
