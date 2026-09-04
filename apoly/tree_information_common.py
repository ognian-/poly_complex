"""Exact spanning-tree information helpers introduced in Work 1206."""
from __future__ import annotations

from itertools import combinations
from functools import lru_cache

from dirichlet_stasheff_common import (
    Network, Q, component_partition, determinant, identity, inverse, matrix,
    mmul, rank, spanning_trees, transpose, weight,
)


@lru_cache(maxsize=None)
def grounded_incidence(network: Network):
    root_vertex = network.vertices[-1]
    retained = tuple(vertex for vertex in network.vertices if vertex != root_vertex)
    positions = {vertex: index for index, vertex in enumerate(retained)}
    rows = [[Q(0) for _ in network.edges] for _ in retained]
    for column, edge in enumerate(network.edges):
        if edge.left != root_vertex:
            rows[positions[edge.left]][column] = 1
        if edge.right != root_vertex:
            rows[positions[edge.right]][column] = -1
    return matrix(rows)


def diagonal(values):
    return matrix(tuple(tuple(Q(values[i]) if i == j else Q(0)
                              for j in range(len(values))) for i in range(len(values))))


@lru_cache(maxsize=None)
def tree_distribution(network: Network):
    trees = spanning_trees(network)
    weighted = tuple((tree, weight(network, tree)) for tree in trees)
    partition = sum((value for _, value in weighted), Q(0))
    if not partition:
        raise ValueError("tree information requires a connected positive-weight fixture")
    return tuple((tree, value / partition) for tree, value in weighted), partition


@lru_cache(maxsize=None)
def inclusion_moment(network: Network, edges):
    distribution, _ = tree_distribution(network)
    required = set(edges)
    return sum((probability for tree, probability in distribution if required <= set(tree)), Q(0))


@lru_cache(maxsize=None)
def probabilities(network: Network):
    return tuple(inclusion_moment(network, (edge,)) for edge in range(len(network.edges)))


@lru_cache(maxsize=None)
def covariance(network: Network):
    p = probabilities(network)
    return matrix(tuple(tuple(
        inclusion_moment(network, (left, right)) - p[left] * p[right]
        for right in range(len(network.edges))) for left in range(len(network.edges))))


@lru_cache(maxsize=None)
def transfer_projection(network: Network):
    incidence = grounded_incidence(network)
    conductance = diagonal(tuple(edge.conductance for edge in network.edges))
    grounded_laplacian = mmul(mmul(incidence, conductance), transpose(incidence))
    green = inverse(grounded_laplacian)
    # This square-root-free form is similar to the orthogonal transfer-current
    # projection: T=A^T (A C A^T)^-1 A C.
    return mmul(mmul(mmul(transpose(incidence), green), incidence), conductance)


@lru_cache(maxsize=None)
def covariance_from_transfer(network: Network):
    transfer = transfer_projection(network)
    p = tuple(transfer[index][index] for index in range(len(network.edges)))
    return matrix(tuple(tuple(
        (p[left] if left == right else Q(0))
        - transfer[left][right] * transfer[right][left]
        for right in range(len(network.edges))) for left in range(len(network.edges))))


def is_forest(network: Network, edges):
    edges = tuple(edges)
    return len(component_partition(network, edges)) == len(network.vertices) - len(edges)


@lru_cache(maxsize=None)
def circuits(network: Network):
    rows = []
    for size in range(2, len(network.edges) + 1):
        for chosen in combinations(range(len(network.edges)), size):
            if is_forest(network, chosen):
                continue
            if all(is_forest(network, tuple(edge for edge in chosen if edge != removed)) for removed in chosen):
                rows.append(chosen)
    return tuple(rows)


@lru_cache(maxsize=None)
def matroid_components(network: Network):
    parent = list(range(len(network.edges)))

    def find(index):
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    for circuit in circuits(network):
        for edge in circuit[1:]:
            union(circuit[0], edge)
    groups = {}
    for edge in range(len(network.edges)):
        groups.setdefault(find(edge), []).append(edge)
    return tuple(sorted((tuple(group) for group in groups.values()), key=lambda group: group[0]))


def all_principal_minors_nonnegative(value):
    return all(
        determinant(tuple(tuple(value[i][j] for j in indices) for i in indices)) >= 0
        for size in range(1, len(value) + 1)
        for indices in combinations(range(len(value)), size)
    )


def component_kernel_exact(value, components):
    return all(
        all(sum((value[row][column] for column in component), Q(0)) == 0 for row in range(len(value)))
        for component in components
    )
