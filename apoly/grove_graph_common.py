"""Small independent graph/grove enumerator for the Grove--Pluecker slice."""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations


Q = Fraction


def components(vertices, edges, chosen):
    parent = {vertex: vertex for vertex in vertices}

    def find(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    def union(left, right):
        left, right = find(left), find(right)
        if left == right:
            return False
        parent[right] = left
        return True

    acyclic = True
    for index in chosen:
        left, right, _ = edges[index]
        acyclic &= union(left, right)
    blocks = {}
    for vertex in vertices:
        blocks.setdefault(find(vertex), set()).add(vertex)
    return acyclic, tuple(sorted((tuple(sorted(block)) for block in blocks.values())))


def subset_weight(edges, chosen):
    value = Q(1)
    for index in chosen:
        value *= Q(edges[index][2])
    return value


def incidence(edge_count, chosen):
    selected = set(chosen)
    return tuple(int(index in selected) for index in range(edge_count))


def tree_ensemble(vertices, edges):
    rows = []
    for chosen in combinations(range(len(edges)), len(vertices) - 1):
        acyclic, blocks = components(vertices, edges, chosen)
        if acyclic and len(blocks) == 1:
            rows.append((incidence(len(edges), chosen), subset_weight(edges, chosen)))
    return tuple(rows)


def grove_ensemble(vertices, edges, boundary, marked_pair=None):
    """Spanning groves with prescribed boundary partition.

    With no marked pair every boundary vertex is a singleton block.  With a
    pair, precisely that pair is together and every other boundary is alone.
    Every graph component must contain boundary, so interior-only components
    are rejected.
    """
    boundary = tuple(boundary)
    pair = frozenset(marked_pair or ())
    target = {frozenset((vertex,)) for vertex in boundary}
    if pair:
        target -= {frozenset((vertex,)) for vertex in pair}
        target.add(pair)
    component_count = len(target)
    rows = []
    for chosen in combinations(range(len(edges)), len(vertices) - component_count):
        acyclic, blocks = components(vertices, edges, chosen)
        if not acyclic or len(blocks) != component_count:
            continue
        induced = {frozenset(set(block) & set(boundary)) for block in blocks}
        if frozenset() not in induced and induced == target:
            rows.append((incidence(len(edges), chosen), subset_weight(edges, chosen)))
    return tuple(rows)


def grove_partition_ensemble(vertices, edges, boundary, partition):
    """Spanning groves realizing an arbitrary prescribed boundary partition."""
    boundary = tuple(boundary)
    target = {frozenset(block) for block in partition}
    if set().union(*target) != set(boundary) or sum(len(block) for block in target) != len(boundary):
        raise ValueError("partition must cover each boundary vertex exactly once")
    rows = []
    for chosen in combinations(range(len(edges)), len(vertices) - len(target)):
        acyclic, blocks = components(vertices, edges, chosen)
        if not acyclic or len(blocks) != len(target):
            continue
        induced = {frozenset(set(block) & set(boundary)) for block in blocks}
        if frozenset() not in induced and induced == target:
            rows.append((incidence(len(edges), chosen), subset_weight(edges, chosen)))
    return tuple(rows)


def graph_fixtures():
    return (
        ("triangle-two-boundary", (0, 1, 2), ((0, 1, 2), (1, 2, 3), (0, 2, 5)), (0, 1)),
        ("square-diagonal", (0, 1, 2, 3), ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7), (0, 2, 11)), (0, 1, 2)),
        ("complete-four", (0, 1, 2, 3), ((0, 1, 2), (0, 2, 3), (0, 3, 5), (1, 2, 7), (1, 3, 11), (2, 3, 13)), (0, 1, 2)),
        ("all-boundary-cycle", (0, 1, 2, 3), ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7)), (0, 1, 2, 3)),
    )
