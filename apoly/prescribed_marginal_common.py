"""Exact prescribed-marginal transport helpers for Works 1492 onward."""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations

from cotangent_ramification_common import rank_q


def normalize(weights):
    weights = tuple(Q(value) for value in weights)
    total = sum(weights, Q(0))
    if total <= 0 or any(value <= 0 for value in weights):
        raise ValueError("marginal weights must be strictly positive")
    return tuple(value / total for value in weights)


def support_from_recipe(recipe):
    m = int(recipe["left_size"]); n = int(recipe["right_size"])
    seed = int(recipe["seed"]); family = recipe["constructor"]
    if m <= 0 or n <= 0:
        raise ValueError("both shores must be nonempty")
    edges = set()
    if family == "complete":
        edges = {(i, j) for i in range(m) for j in range(n)}
    elif family == "band":
        for i in range(m):
            center = (i * n // m + seed) % n
            edges.add((i, center)); edges.add((i, (center + 1) % n))
    elif family == "cycle":
        for i in range(m):
            center = (i + seed) % n
            edges.add((i, center)); edges.add((i, (center + 1) % n))
    elif family == "two-component":
        left_cut = max(1, m // 2); right_cut = max(1, n // 2)
        edges |= {(i, j) for i in range(left_cut) for j in range(right_cut)}
        edges |= {(i, j) for i in range(left_cut, m) for j in range(right_cut, n)}
    elif family == "staircase":
        for i in range(m):
            bound = 1 + ((i + seed) * n // m)
            for j in range(min(n, bound)): edges.add((i, j))
        for j in range(n): edges.add((m - 1, j))
    elif family == "sparse":
        for i in range(m):
            edges.add((i, (i + seed) % n))
            if (i + seed) % 2 == 0: edges.add((i, (i + seed + 1) % n))
    else:
        raise ValueError(f"unknown support family: {family}")
    left = normalize(1 + ((seed + 2 * i) % 3) for i in range(m))
    right = normalize(1 + ((seed + 3 * j + 1) % 4) for j in range(n))
    return tuple(sorted(edges)), left, right


def incidence_matrix(m, n, edges):
    edges = tuple(edges)
    rows = []
    for i in range(m):
        rows.append(tuple(Q(int(left == i)) for left, _ in edges))
    for j in range(n):
        rows.append(tuple(Q(int(right == j)) for _, right in edges))
    return tuple(rows)


def components(m, n, edges):
    vertices = tuple(("x", i) for i in range(m)) + tuple(("y", j) for j in range(n))
    adjacency = {vertex: set() for vertex in vertices}
    for i, j in edges:
        adjacency[("x", i)].add(("y", j)); adjacency[("y", j)].add(("x", i))
    answer = []
    unseen = set(vertices)
    while unseen:
        start = min(unseen); stack = [start]; block = set()
        while stack:
            vertex = stack.pop()
            if vertex in block: continue
            block.add(vertex); unseen.discard(vertex)
            stack.extend(adjacency[vertex] - block)
        answer.append(tuple(sorted(block)))
    return tuple(sorted(answer))


def component_balances(m, n, edges, left_marginal, right_marginal):
    answer = []
    for block in components(m, n, edges):
        left = sum((left_marginal[i] for side, i in block if side == "x"), Q(0))
        right = sum((right_marginal[j] for side, j in block if side == "y"), Q(0))
        answer.append(left - right)
    return tuple(answer)


def linear_profile(m, n, edges, left_marginal, right_marginal):
    matrix = incidence_matrix(m, n, edges)
    component_rows = components(m, n, edges)
    rank = rank_q(matrix)
    edge_count = len(tuple(edges)); component_count = len(component_rows)
    balances = component_balances(m, n, edges, left_marginal, right_marginal)
    return {
        "left_size": m, "right_size": n, "edges": edge_count,
        "components": component_count, "rank": rank,
        "kernel_dimension": edge_count - rank,
        "cokernel_dimension": m + n - rank,
        "component_balances": balances,
        "linearly_compatible": all(value == 0 for value in balances),
    }


def all_left_subsets(m):
    for size in range(m + 1):
        for subset in combinations(range(m), size): yield subset


def hall_slacks(m, n, edges, left_marginal, right_marginal):
    edge_set = set(edges); rows = []
    for subset in all_left_subsets(m):
        neighbors = tuple(j for j in range(n) if any((i, j) in edge_set for i in subset))
        demand = sum((left_marginal[i] for i in subset), Q(0))
        capacity = sum((right_marginal[j] for j in neighbors), Q(0))
        rows.append((tuple(subset), neighbors, capacity - demand))
    return tuple(rows)


def first_hall_obstruction(m, n, edges, left_marginal, right_marginal):
    bad = [row for row in hall_slacks(m, n, edges, left_marginal, right_marginal) if row[2] < 0]
    return min(bad, key=lambda row: (len(row[0]), row[0])) if bad else None
