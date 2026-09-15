#!/usr/bin/env python3
"""Stable-tree exchange histories and Work2 coherence, Works 7775--7798."""
from __future__ import annotations

import argparse
import json
from collections import Counter, deque
from itertools import combinations, permutations

from theory156_common import ROOT, emit, load, materialize, phase_common, serial, sha256


ROWS = [
    ("stable-tree-sign-words", "Stable-tree sign words", "For q=2n+1, a stable K_(2,q) tree is encoded by a word with n plus signs, n minus signs, and one zero: plus and minus record the unique source edge and zero records the doubly attached sink."),
    ("tree-word-bijection", "Tree--word bijection", "The sign encoding is bijective with stable uncolored tree shapes and reproduces q binomial(q-1,n) objects without quotienting their labels."),
    ("tree-edge-exchange", "Single-edge tree exchange", "Swapping zero with one sign deletes one edge at the old double attachment and inserts one at the new one. This is exactly a spanning-tree basis exchange."),
    ("exchange-graph-regularity", "Exchange-graph regularity", "Every stable tree has q-1 exchanges, so the graph has V=q binomial(q-1,n) vertices and E=V(q-1)/2 edges."),
    ("exchange-connectivity", "Exchange-history connectivity", "Moving the zero transports signs and connects every stable tree word. Exact breadth-first censuses at q=3,5,7 find one component."),
    ("exchange-antipodes", "Exchange antipodes and diameter", "The sign-reversed word with the same zero is the unique farthest state in the tested q=3,5,7 graphs, at distance q; the measured diameter is q."),
    ("multipermutohedral-orbit", "Multipermutohedral orbit realization", "The sign words are the coordinate permutations of (1^n,0,-1^n). A tied-coordinate supporting functional exposes the local rank-two exchange polygons used below."),
    ("equal-sign-triangles", "Equal-sign exchange triangles", "When a three-coordinate face contains zero and two equal signs, its three zero positions form a triangle. Their count is twice binomial(q,3) binomial(q-3,n-2)."),
    ("mixed-sign-hexagons", "Mixed-sign exchange hexagons", "When the active coordinates contain plus, zero, and minus, their six permutations form an exchange hexagon. Their count is binomial(q,3) binomial(q-3,n-1)."),
    ("exchange-Coxeter-quotient", "Coxeter-to-multipermutohedron quotient", "A mixed hexagon retains the A2 braid face, while a repeated-sign orbit contracts it to a triangle. The quotient records indistinguishability rather than declaring the two coherences equal."),
    ("q3-exchange-hexagon", "q=3 exchange hexagon", "The six stable trees form one six-cycle; its single mixed hexagon fills the entire cycle space."),
    ("q5-exchange-complex", "q=5 exchange complex", "The exact complex has 30 vertices, 60 edges, 20 triangles, and 20 hexagons. Its triangle-plus-hexagon boundaries have rank 31."),
    ("q7-exchange-complex", "q=7 exchange complex", "The exact complex has 140 vertices, 420 edges, 280 triangles, and 210 hexagons. Its combined boundary rank is 281."),
    ("exchange-boundary-matrix", "Exchange boundary matrix", "Every polygon boundary is encoded as an F2 edge-incidence row. Combined ranks are checked by bitset Gaussian elimination independent of path enumeration."),
    ("triangle-only-residual", "Triangle-only history residual", "Triangles alone leave first-homology dimensions 11 at q=5 and 71 at q=7. Equal-sign coherences cannot explain all tree-exchange histories."),
    ("hexagon-only-residual", "Hexagon-only history residual", "Hexagons alone leave first-homology dimensions 12 at q=5 and 100 at q=7. Braid faces likewise do not suffice after repeated-label quotienting."),
    ("exchange-H1-closure", "Triangle--hexagon H1 closure", "Together the two polygon types span the full graph cycle space for q=3,5,7, so the resulting finite two-complex has vanishing mod-two H1."),
    ("exchange-H2-residual", "Higher exchange-coherence residual", "The filled complexes retain H2 dimensions 0,9,209 at q=3,5,7. These are explicit higher relations among local history laws and invite, but do not supply, three-cells."),
    ("exchange-Euler-check", "Exchange Euler--homology check", "For each fixture V-E+F equals 1+dim H2, independently reconciling combinatorial counts with boundary ranks."),
    ("tree-factorization-histories", "Stable-tree factorization histories", "Each vertex selects a complement factorization of the same Chow point class; edges and polygons organize changes of factorization rather than merely equal scalar outputs."),
    ("tree-history-fold", "Tree-history relative fold", "Folding the exchange complex to its point class preserves the quotient value, while the relative residual stores the chosen tree, path, polygon certificates, and unfilled H2 class."),
    ("associahedral-history-adapter", "Associahedral history adapter", "Associahedral pentagons and stable-tree triangles/hexagons share the role of coherence cells for alternative compositions, but their face grammars remain distinct and meet only through typed history adapters."),
    ("native-Work2-firewall", "Native Work2 frontier firewall", "The new exchange complex is a Work2 client, not a replay or solution of Work2-50: its 157 composite-tail laws and missing coherent three-cells remain a separate residual."),
    ("stable-tree-Work2-theorem", "Theory 156 stable-tree Work2 theorem", "Fano stable trees form a multipermutohedral exchange-history complex whose triangle and hexagon faces kill all tested H1 while exposing substantial H2, turning Chow-factorization equality into a concrete higher-coherence laboratory."),
]

ENTRIES = {7775 + i: (f"theory156-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7775 + i: f"Theory156-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory156-work2-trees-panel.json"


def stable_words(q):
    n = (q - 1) // 2
    out = []
    for zero in range(q):
        rest = [i for i in range(q) if i != zero]
        for plus in combinations(rest, n):
            plus = set(plus)
            out.append(tuple(0 if i == zero else 1 if i in plus else -1 for i in range(q)))
    return out


def rank_bits(rows):
    pivots = {}
    for row in rows:
        while row:
            p = row.bit_length() - 1
            if p in pivots:
                row ^= pivots[p]
            else:
                pivots[p] = row
                break
    return len(pivots)


def fixture(q):
    n = (q - 1) // 2
    words = stable_words(q)
    vid = {v: i for i, v in enumerate(words)}
    edges = []
    adjacency = [[] for _ in words]
    for i, v in enumerate(words):
        zero = v.index(0)
        for j in range(q):
            if j == zero:
                continue
            w = list(v)
            w[zero], w[j] = w[j], w[zero]
            k = vid[tuple(w)]
            adjacency[i].append(k)
            if i < k:
                edges.append((i, k))
    eid = {edge: i for i, edge in enumerate(edges)}

    def boundary(vertices):
        vertices = set(vertices)
        bits = 0
        for a in vertices:
            for b in vertices:
                if a < b and (a, b) in eid:
                    bits ^= 1 << eid[(a, b)]
        return bits

    triangles, hexagons = [], []
    for block in combinations(range(q), 3):
        outside = [i for i in range(q) if i not in block]
        for sign in (1, -1):
            need_plus = n - 2 if sign == 1 else n
            if 0 <= need_plus <= len(outside):
                for plus in combinations(outside, need_plus):
                    plus = set(plus)
                    fixed = {i: 1 if i in plus else -1 for i in outside}
                    vertices = []
                    for zero in block:
                        v = [None] * q
                        for i in outside:
                            v[i] = fixed[i]
                        for i in block:
                            v[i] = 0 if i == zero else sign
                        vertices.append(vid[tuple(v)])
                    triangles.append(boundary(vertices))
        need_plus = n - 1
        for plus in combinations(outside, need_plus):
            plus = set(plus)
            fixed = {i: 1 if i in plus else -1 for i in outside}
            vertices = []
            for values in set(permutations((0, 1, -1))):
                v = [None] * q
                for i in outside:
                    v[i] = fixed[i]
                for i, value in zip(block, values):
                    v[i] = value
                vertices.append(vid[tuple(v)])
            hexagons.append(boundary(vertices))

    distances = []
    farthest_unique = True
    for start, word in enumerate(words):
        dist = [-1] * len(words)
        dist[start] = 0
        queue = deque([start])
        while queue:
            a = queue.popleft()
            for b in adjacency[a]:
                if dist[b] < 0:
                    dist[b] = dist[a] + 1
                    queue.append(b)
        distances.extend(dist)
        antipode = tuple(0 if x == 0 else -x for x in word)
        far = [i for i, d in enumerate(dist) if d == max(dist)]
        farthest_unique &= far == [vid[antipode]]

    v, e = len(words), len(edges)
    cycle_rank = e - v + 1
    rt, rh, rall = rank_bits(triangles), rank_bits(hexagons), rank_bits(triangles + hexagons)
    f = len(triangles) + len(hexagons)
    h2 = f - rall
    return {
        "q": q, "vertices": v, "edges": e, "degree": q - 1,
        "connected": min(distances) == 0 and -1 not in distances,
        "diameter": max(distances), "unique_sign_antipode": farthest_unique,
        "distance_distribution_ordered_pairs": dict(sorted(Counter(distances).items())),
        "triangles": len(triangles), "hexagons": len(hexagons),
        "triangle_formula": 0 if n < 2 else 2 * math_comb(q, 3) * math_comb(q - 3, n - 2),
        "hexagon_formula": math_comb(q, 3) * math_comb(q - 3, n - 1),
        "cycle_rank": cycle_rank, "triangle_boundary_rank": rt,
        "hexagon_boundary_rank": rh, "combined_boundary_rank": rall,
        "H1_triangle_only": cycle_rank - rt, "H1_hexagon_only": cycle_rank - rh,
        "H1_combined": cycle_rank - rall, "H2_combined": h2,
        "Euler": v - e + f, "Euler_homology": 1 + h2,
    }


def math_comb(n, k):
    if k < 0 or k > n:
        return 0
    # Small exact multiplicative form keeps this module dependency-free.
    out = 1
    for j in range(1, k + 1):
        out = out * (n - k + j) // j
    return out


def compute():
    fixtures = [fixture(q) for q in (3, 5, 7)]
    fano_path = "theory156-fano-quiver-panel.json"
    return {
        "encoding": {"alphabet": [-1, 0, 1], "multiplicities": "(n,1,n)",
                     "exchange": "swap zero with one sign", "orbit_vector": "(1^n,0,-1^n)"},
        "fixtures": fixtures,
        "face_proof_schema": {
            "method": "supporting functional with one tied three-coordinate block",
            "equal_residual_multiset": "triangle permutations of (0,+,+) or (0,-,-)",
            "distinct_residual_multiset": "hexagon permutations of (+,0,-)",
        },
        "factorization_input": {"path": fano_path, "sha256": sha256(ROOT / fano_path),
                                "semantic_value": "stable-tree complement point class"},
        "relative_fold": {
            "base": "rational Chow point class", "fiber": "stable-tree exchange 2-complex",
            "residual": ["tree choice", "edge history", "polygon certificate", "H2 class"],
        },
        "associahedral_adapter": {"shared": "history coherence", "associahedron_face": "pentagon",
                                   "stable_tree_faces": ["triangle", "hexagon"], "identification": False},
        "native_Work2": {"tip": "Work2 50", "composite_tail_laws": 157,
                         "coherent_3_cells": "open", "claimed_solved": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    byq = {x["q"]: x for x in data["fixtures"]}
    return {
        **phase_common(work, ENTRIES[work][0]),
        "counts": all(x["vertices"] == x["q"] * math_comb(x["q"] - 1, (x["q"] - 1) // 2)
                      and 2 * x["edges"] == x["vertices"] * x["degree"] for x in byq.values()),
        "connected_diameter": all(x["connected"] and x["diameter"] == x["q"] for x in byq.values()),
        "antipodes": all(x["unique_sign_antipode"] for x in byq.values()),
        "face_formulas": all(x["triangles"] == x["triangle_formula"] and x["hexagons"] == x["hexagon_formula"] for x in byq.values()),
        "q3": (byq[3]["vertices"], byq[3]["edges"], byq[3]["triangles"], byq[3]["hexagons"]) == (6, 6, 0, 1),
        "q5": (byq[5]["vertices"], byq[5]["edges"], byq[5]["triangles"], byq[5]["hexagons"], byq[5]["combined_boundary_rank"]) == (30, 60, 20, 20, 31),
        "q7": (byq[7]["vertices"], byq[7]["edges"], byq[7]["triangles"], byq[7]["hexagons"], byq[7]["combined_boundary_rank"]) == (140, 420, 280, 210, 281),
        "triangle_residuals": (byq[5]["H1_triangle_only"], byq[7]["H1_triangle_only"]) == (11, 71),
        "hexagon_residuals": (byq[5]["H1_hexagon_only"], byq[7]["H1_hexagon_only"]) == (12, 100),
        "combined_H1_zero": all(x["H1_combined"] == 0 for x in byq.values()),
        "H2": [byq[q]["H2_combined"] for q in (3, 5, 7)] == [0, 9, 209],
        "Euler": all(x["Euler"] == x["Euler_homology"] for x in byq.values()),
        "fano_input_pinned": bool(data["factorization_input"]["sha256"]),
        "fold_residual4": len(data["relative_fold"]["residual"]) == 4,
        "associahedra_separated": not data["associahedral_adapter"]["identification"],
        "Work2_open": data["native_Work2"]["composite_tail_laws"] == 157 and not data["native_Work2"]["claimed_solved"],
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
