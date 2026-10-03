"""Exact finite controls, not verification of the source's Cheeger theorem."""
from fractions import Fraction as F
from itertools import combinations
import json


def packet(n, edges):
    a = [[F(0) for _ in range(n)] for _ in range(n)]
    d = [F(0) for _ in range(n)]
    for edge, weight in edges:
        for u in edge:
            d[u] += weight
        for u, v in combinations(edge, 2):
            a[u][v] += weight / (len(edge) - 1)
            a[v][u] += weight / (len(edge) - 1)
    return a, d


def cut(n, edges, subset):
    _, degrees = packet(n, edges)
    small = min(sum(degrees[u] for u in subset),
                sum(degrees[u] for u in range(n) if u not in subset))
    crossing = [(e, w) for e, w in edges if 0 < len(set(e) & subset) < len(e)]
    raw = sum(w for _, w in crossing) / small
    diffusion = sum(w * len(set(e) & subset) * (len(e) - len(set(e) & subset))
                    / (len(e) - 1) for e, w in crossing) / small
    return raw, diffusion


triangle = [((0, 1, 2), F(1))]
pairwise = [(e, F(1, 2)) for e in combinations(range(3), 2)]
assert packet(3, triangle) == packet(3, pairwise)
assert cut(3, triangle, {0}) == cut(3, pairwise, {0}) == (F(1), F(1))
# On four vertices a balanced cut exposes the difference, with identical A,D.
tetra = [((0, 1, 2, 3), F(1))]
clique = [(e, F(1, 3)) for e in combinations(range(4), 2)]
assert packet(4, tetra) == packet(4, clique)
assert cut(4, tetra, {0, 1}) == (F(1, 2), F(2, 3))
assert cut(4, clique, {0, 1}) == (F(2, 3), F(2, 3))
# K3,3 is connected, but its full-neighborhood hypergraph has two components.
g_edges = [((u, v), F(1)) for u in range(3) for v in range(3, 6)]
ga, gd = packet(6, g_edges)
h_edges = [(tuple(v for v in range(6) if ga[u][v]), F(1)) for u in range(6)]
ha, hd = packet(6, h_edges)
assert gd == hd == [F(3)] * 6
g_lap = [[(gd[u] if u == v else F(0)) - ga[u][v] for v in range(6)] for u in range(6)]
h_lap = [[(hd[u] if u == v else F(0)) - ha[u][v] for v in range(6)] for u in range(6)]
mode = [F(1)] * 3 + [F(-1)] * 3
assert sum(mode[u] * hd[u] for u in range(6)) == 0
assert all(sum(h_lap[u][v] * mode[v] for v in range(6)) == 0 for u in range(6))
assert [sum(g_lap[u][v] * mode[v] for v in range(6)) for u in range(6)] == [F(6) * x for x in mode]
assert cut(6, h_edges, {0, 1, 2}) == (F(0), F(0))

print(json.dumps({
    "schema": "SeptemberFiniteSourceControl-v1",
    "paper_id": "2609.16286v1",
    "method": "exact Fraction incidence sums and matrix-vector products",
    "same_operator_distinct_cut": {
        "same_adjacency_and_degree": True,
        "four_edge_cut": {"raw": "1/2", "diffusion": "2/3"},
        "pairwise_clique_cut": {"raw": "2/3", "diffusion": "2/3"},
    },
    "bipartite_square_control": {
        "graph": "K3,3", "degree": 3,
        "negative_adjacency_mode": "-3",
        "source_neighborhood_hypergraph_nonconstant_kernel": True,
        "hypergraph_cut_conductance": "0",
        "source_claimed_second_normalized_eigenvalue_lower_bound": "1/6",
        "conclusion": "Refutes the printed all-regular-expander positive-gap implication on this finite input; an infinite family would additionally require family-level hypotheses.",
    },
    "non_claims": ["No verification of the Cheeger theorem or expander family imports", "No native atlas binding or formal proof", "No higher homology or circulation theorem"],
    "automatic_promotions": 0,
}, indent=2))
