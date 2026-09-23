"""Independent, Sage-free reconstruction of the Theory 252 W(3,3) packet."""
from __future__ import annotations

from collections import deque

from theory227_building_overlap import (
    canonical_apartments, isotropic_lines, normalize, pairing, projective_points,
)
from theory241_common import load, valid_digest


Q = 3


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(4)) % Q
                       for j in range(4)) for i in range(4))


def act_point(matrix, point):
    return normalize(tuple(sum(matrix[i][j] * point[j] for j in range(4)) % Q
                           for i in range(4)))


def check():
    packet = load("theory252-w33-normalizer.json")
    assert valid_digest(packet)
    row = packet["exact"]
    points = projective_points()
    lines = isotropic_lines(points)
    apartments = canonical_apartments(points, lines)
    pindex = {point: i for i, point in enumerate(points)}
    lindex = {frozenset(line): i for i, line in enumerate(lines)}
    nodes = [tuple(node) for node in row["node_addresses"]]
    edges = [tuple(edge) for edge in row["edge_addresses"]]
    node_index = {node: i for i, node in enumerate(nodes)}
    edge_index = {edge: i for i, edge in enumerate(edges)}
    matrices = [tuple(tuple(v % Q for v in line) for line in matrix)
                for matrix in row["normalizer_matrices"]]
    vperms = [tuple(perm) for perm in row["normalizer_vertex_permutations"]]
    eperms = [tuple(perm) for perm in row["normalizer_edge_permutations"]]
    assert len(points) == len(lines) == 40
    assert len(nodes) == 20 and len(edges) == 24
    assert len(matrices) == len(set(matrices)) == 32
    assert len(vperms) == len(eperms) == 32

    # Rebuild each geometric action directly from the matrix entries and
    # independently verify the signed point-to-line boundary relation.
    identity = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    assert identity in matrices
    matrix_index = {matrix: i for i, matrix in enumerate(matrices)}
    for index, matrix in enumerate(matrices):
        def image(node):
            kind, address = node
            if kind == "P":
                return (kind, pindex[act_point(matrix, points[address])])
            image_line = frozenset(act_point(matrix, point)
                                   for point in lines[address])
            return (kind, lindex[image_line])

        # A symplectic multiplier may be projectively trivial, but pairings
        # must be unchanged for every standard basis pair.
        basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
        for left in basis:
            for right in basis:
                raw_left = tuple(sum(matrix[i][j] * left[j] for j in range(4)) % Q
                                 for i in range(4))
                raw_right = tuple(sum(matrix[i][j] * right[j] for j in range(4)) % Q
                                  for i in range(4))
                assert pairing(raw_left, raw_right) == pairing(left, right)
        assert tuple(node_index[image(node)] for node in nodes) == vperms[index]
        assert tuple(edge_index[(image(("P", p))[1], image(("L", l))[1])]
                     for p, l in edges) == eperms[index]
        assert {image(node) for node in apartments[0]} == set(apartments[0])
        for edge, target in zip(edges, eperms[index]):
            p, l = edge
            pp, ll = edges[target]
            assert vperms[index][node_index[("P", p)]] == node_index[("P", pp)]
            assert vperms[index][node_index[("L", l)]] == node_index[("L", ll)]

    for i, left in enumerate(matrices):
        for j, right in enumerate(matrices):
            product = matrix_index[matmul(left, right)]
            assert vperms[product] == tuple(vperms[i][vperms[j][v]]
                                           for v in range(len(nodes)))
            assert eperms[product] == tuple(eperms[i][eperms[j][e]]
                                           for e in range(len(edges)))

    adj = {node: set() for node in nodes}
    for p, l in edges:
        assert points[p] in lines[l]
        adj[("P", p)].add(("L", l))
        adj[("L", l)].add(("P", p))
    seen = {nodes[0]}
    todo = deque([nodes[0]])
    while todo:
        for node in adj[todo.popleft()]:
            if node not in seen:
                seen.add(node)
                todo.append(node)
    assert seen == set(nodes)
    assert len(edges) - len(nodes) + 1 == row["subgraph"]["H1_rank"] == 5
    assert row["ambient"]["H1_rank"] == 160 - 80 + 1 == 81

    traces = [1 - sum(i == v for i, v in enumerate(vp))
              + sum(i == e for i, e in enumerate(ep))
              for vp, ep in zip(vperms, eperms)]
    assert sum(traces) == 0
    assert row["subgraph"]["H1_N_invariants_over_Q"] == 0
    base = set(apartments[0])
    pointwise = [i for i, vp in enumerate(vperms)
                 if all(nodes[vp[node_index[node]]] == node for node in base)]
    assert len(pointwise) == 4
    assert sum(traces[i] for i in pointwise) == 12
    assert row["subgraph"]["H1_K_invariants_over_Q"] == 3
    assert sorted((5 - traces[i]) // 2 for i in pointwise) == [0, 0, 2, 2]

    # For a graph inclusion, the integral cycle lattice is primitive: an
    # ambient cycle whose positive multiple is supported on this subgraph
    # already has every exterior edge coefficient zero.
    assert set(edges).issubset({(pindex[point], l)
                                for l, line in enumerate(lines)
                                for point in line})
    assert row["checks"]["inclusion_primitive_as_graph_subcomplex"]
    print("Theory252 W33 independent reconstruction: 32 actions, 1024 laws, "
          "20 vertices, 24 edges, H1=5, K-invariants=3, N-invariants=0")


if __name__ == "__main__":
    check()
