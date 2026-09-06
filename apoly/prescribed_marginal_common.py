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


def exact_transport(m, n, edges, left_marginal, right_marginal):
    """Deterministic rational max flow and the induced edge transport."""
    edges = tuple(edges); left_marginal = tuple(map(Q, left_marginal)); right_marginal = tuple(map(Q, right_marginal))
    if sum(left_marginal, Q(0)) != sum(right_marginal, Q(0)):
        return {"feasible": False, "value": Q(0), "edge_weights": (), "cut": "unequal-total-mass"}
    total = sum(left_marginal, Q(0)); source = 0
    xnodes = tuple(1 + i for i in range(m)); ynodes = tuple(1 + m + j for j in range(n)); sink = 1 + m + n
    capacity = {}
    def add(u, v, value):
        capacity[(u, v)] = capacity.get((u, v), Q(0)) + Q(value)
        capacity.setdefault((v, u), Q(0))
    for i, value in enumerate(left_marginal): add(source, xnodes[i], value)
    for i, j in edges: add(xnodes[i], ynodes[j], total)
    for j, value in enumerate(right_marginal): add(ynodes[j], sink, value)
    flow = {arc: Q(0) for arc in capacity}
    nodes = tuple(range(sink + 1))
    while True:
        parent = {source: None}; queue = [source]
        while queue and sink not in parent:
            u = queue.pop(0)
            for v in nodes:
                if v not in parent and capacity.get((u, v), Q(0)) - flow.get((u, v), Q(0)) > 0:
                    parent[v] = u; queue.append(v)
        if sink not in parent: break
        path = []; v = sink
        while v != source:
            u = parent[v]; path.append((u, v)); v = u
        delta = min(capacity[arc] - flow[arc] for arc in path)
        for u, v in path:
            flow[(u, v)] += delta; flow[(v, u)] -= delta
    value = sum(flow[(source, x)] for x in xnodes)
    weights = tuple(flow[(xnodes[i], ynodes[j])] for i, j in edges)
    reachable = {source}; queue = [source]
    while queue:
        u = queue.pop(0)
        for v in nodes:
            if v not in reachable and capacity.get((u, v), Q(0)) - flow.get((u, v), Q(0)) > 0:
                reachable.add(v); queue.append(v)
    return {
        "feasible": value == total, "value": value,
        "edge_weights": weights if value == total else (),
        "cut": tuple(sorted(reachable)) if value != total else (),
    }


def marginal_sums(m, n, edges, weights):
    left = tuple(sum((Q(value) for (i, _), value in zip(edges, weights) if i == row), Q(0)) for row in range(m))
    right = tuple(sum((Q(value) for (_, j), value in zip(edges, weights) if j == column), Q(0)) for column in range(n))
    return left, right


def independent_row_indices(matrix):
    chosen = []; current = []
    for index, row in enumerate(matrix):
        trial = current + [row]
        if rank_q(trial) > len(current):
            chosen.append(index); current = trial
    return tuple(chosen)


def solve_square(matrix, vector):
    size = len(matrix)
    if size == 0: return ()
    work = [[Q(value) for value in row] + [Q(vector[i])] for i, row in enumerate(matrix)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column]), None)
        if pivot is None: raise ValueError("singular square system")
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]; work[column] = [value / scale for value in work[column]]
        for row in range(size):
            if row == column or not work[row][column]: continue
            scale = work[row][column]
            work[row] = [left - scale * right for left, right in zip(work[row], work[column])]
    return tuple(row[-1] for row in work)


def transport_vertices(m, n, edges, left_marginal, right_marginal):
    """Enumerate distinct rational vertices by basic feasible solutions."""
    edges = tuple(edges); matrix = incidence_matrix(m, n, edges); target = tuple(map(Q, left_marginal)) + tuple(map(Q, right_marginal))
    rank = rank_q(matrix); row_indices = independent_row_indices(matrix)
    if len(row_indices) != rank: raise AssertionError("independent row extraction failed")
    reduced_target = tuple(target[i] for i in row_indices); vertices = set()
    for basis in combinations(range(len(edges)), rank):
        square = tuple(tuple(matrix[i][j] for j in basis) for i in row_indices)
        if rank_q(square) != rank: continue
        basic = solve_square(square, reduced_target)
        if any(value < 0 for value in basic): continue
        vector = [Q(0)] * len(edges)
        for column, value in zip(basis, basic): vector[column] = value
        if all(sum(matrix[i][j] * vector[j] for j in range(len(edges))) == target[i] for i in range(m + n)):
            vertices.add(tuple(vector))
    return tuple(sorted(vertices))


def vertex_barycenter(m, n, edges, left_marginal, right_marginal):
    vertices = transport_vertices(m, n, edges, left_marginal, right_marginal)
    if not vertices: raise ValueError("transportation polytope is empty")
    return tuple(sum((vertex[j] for vertex in vertices), Q(0)) / len(vertices) for j in range(len(tuple(edges)))), vertices


def compose_transport(m, n, p, edges_xy, weights_xy, edges_yz, weights_yz, shared_marginal):
    """Glue two joint transports along a strictly positive shared marginal."""
    shared = tuple(map(Q, shared_marginal))
    if len(shared) != n or any(value <= 0 for value in shared):
        raise ValueError("composition requires a strictly positive shared marginal")
    left = {(i, j): Q(value) for (i, j), value in zip(edges_xy, weights_xy)}
    right = {(j, k): Q(value) for (j, k), value in zip(edges_yz, weights_yz)}
    joint = {}
    for i in range(m):
        for j in range(n):
            for k in range(p):
                value = left.get((i, j), Q(0)) * right.get((j, k), Q(0)) / shared[j]
                if value: joint[(i, j, k)] = value
    composite_edges = tuple((i, k) for i in range(m) for k in range(p)
                            if sum((joint.get((i, j, k), Q(0)) for j in range(n)), Q(0)))
    composite_weights = tuple(sum((joint.get((i, j, k), Q(0)) for j in range(n)), Q(0)) for i, k in composite_edges)
    return joint, composite_edges, composite_weights
