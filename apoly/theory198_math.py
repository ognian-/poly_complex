#!/usr/bin/env python3
"""Exact and explicitly labelled numerical clients for Theory 198."""
from __future__ import annotations

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
from math import comb, exp, log, sqrt


Q = Fraction


def box_graph(dimension):
    vertices = list(product(range(3), repeat=dimension))
    adjacency = {vertex: set() for vertex in vertices}
    for vertex in vertices:
        for axis in range(dimension):
            for step in (-1, 1):
                neighbor = list(vertex)
                neighbor[axis] += step
                neighbor = tuple(neighbor)
                if 0 <= neighbor[axis] < 3:
                    adjacency[vertex].add(neighbor)
    edges = sorted((u, v) for u in vertices for v in adjacency[u] if u < v)
    return vertices, adjacency, edges


def divisor_box_formula(dimension):
    distribution = []
    for middle in range(dimension):
        curvature = 3 - 2 * dimension - 2 * middle
        multiplicity = dimension * 2 ** (dimension - middle) * comb(dimension - 1, middle)
        distribution.append((curvature, multiplicity))
    distribution.sort()
    edges = 2 * dimension * 3 ** (dimension - 1)
    return {
        "dimension": dimension,
        "vertices": 3 ** dimension,
        "edges": edges,
        "distribution": distribution,
        "class_by_middle": [
            {"middle_coordinates": middle,
             "curvature": 3 - 2 * dimension - 2 * middle,
             "multiplicity": dimension * 2 ** (dimension - middle) * comb(dimension - 1, middle)}
            for middle in range(dimension)
        ],
        "multiplicity_generating_polynomial": f"2*{dimension}*(2+z)^{dimension-1}",
        "mean": Q(11 - 8 * dimension, 3),
        "variance": Q(8 * (dimension - 1), 9),
        "normalized_limit": Q(-8, 3),
        "middle_law": f"Binomial({dimension-1},1/3)",
    }


def divisor_box_enumeration(dimension):
    vertices, adjacency, edges = box_graph(dimension)
    distribution = Counter(4 - len(adjacency[u]) - len(adjacency[v]) for u, v in edges)
    mean = sum(Q(k * n) for k, n in distribution.items()) / len(edges)
    variance = sum(Q(n) * (Q(k) - mean) ** 2 for k, n in distribution.items()) / len(edges)
    return {
        "dimension": dimension,
        "vertices": len(vertices),
        "edges": len(edges),
        "distribution": sorted(distribution.items()),
        "mean": mean,
        "variance": variance,
    }


def divisor_box_packet(max_dimension=8):
    rows = []
    for dimension in range(1, max_dimension + 1):
        formula = divisor_box_formula(dimension)
        enumeration = divisor_box_enumeration(dimension)
        rows.append({
            **formula,
            "enumeration_agrees": all(formula[key] == enumeration[key]
                                      for key in ("vertices", "edges", "distribution", "mean", "variance")),
        })
    return rows


def graph_from_edges(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    return adjacency


def cycle_graph(size):
    vertices = list(range(size))
    return graph_from_edges(vertices, [(i, (i + 1) % size) for i in vertices])


def heawood_graph():
    """Incidence graph of the Fano plane; 14 vertices, cubic, girth six."""
    lines = ((0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6),
             (4, 5, 0), (5, 6, 1), (6, 0, 2))
    vertices = [("p", i) for i in range(7)] + [("l", i) for i in range(7)]
    edges = [(('p', point), ('l', line)) for line, points in enumerate(lines) for point in points]
    return graph_from_edges(vertices, edges)


def graph_edges(adjacency):
    return sorted([(u, v) for u in adjacency for v in adjacency[u] if repr(u) < repr(v)],
                  key=repr)


def graph_girth(adjacency):
    best = None
    for start in adjacency:
        distance = {start: 0}
        parent = {start: None}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            for neighbor in adjacency[vertex]:
                if neighbor not in distance:
                    distance[neighbor] = distance[vertex] + 1
                    parent[neighbor] = vertex
                    queue.append(neighbor)
                elif parent[vertex] != neighbor:
                    length = distance[vertex] + distance[neighbor] + 1
                    best = length if best is None else min(best, length)
    return best


def conductance_curvatures(adjacency, weights=None):
    """Girth-at-least-six prescribed-flow curvature from arXiv:2606.09017."""
    edges = graph_edges(adjacency)
    if weights is None:
        weights = {edge: 1.0 for edge in edges}

    def weight(left, right):
        edge = (left, right) if repr(left) < repr(right) else (right, left)
        return weights[edge]

    mass = {vertex: sum(weight(vertex, neighbor) for neighbor in adjacency[vertex])
            for vertex in adjacency}
    return {
        edge: 2.0 * weights[edge] * (1.0 / mass[edge[0]] + 1.0 / mass[edge[1]]) - 2.0
        for edge in edges
    }


def prescribed_conductance_flow(adjacency, *, steps=300, step_size=0.04, epsilon=0.08):
    """Finite numerical diagnostic; not a proof of the infinite-graph theorem."""
    edges = graph_edges(adjacency)
    target = conductance_curvatures(adjacency)
    weights = {edge: exp(epsilon * (((7 * i) % 11) - 5) / 5.0) for i, edge in enumerate(edges)}
    scale = len(edges) / sum(weights.values())
    weights = {edge: value * scale for edge, value in weights.items()}
    trajectory = []
    for step in range(steps + 1):
        curvature = conductance_curvatures(adjacency, weights)
        log_l2 = sum(log(weights[edge]) ** 2 for edge in edges)
        curvature_l2 = sum((curvature[edge] - target[edge]) ** 2 for edge in edges)
        if step in {0, 1, 2, 5, 10, 25, 50, 100, 200, steps}:
            trajectory.append({
                "step": step, "log_metric_l2": log_l2, "curvature_l2": curvature_l2,
                "minimum_weight": min(weights.values()), "maximum_weight": max(weights.values()),
            })
        if step == steps:
            break
        weights = {
            edge: weights[edge] * exp(-step_size * (curvature[edge] - target[edge]))
            for edge in edges
        }
        scale = len(edges) / sum(weights.values())
        weights = {edge: value * scale for edge, value in weights.items()}
    return {"target": target, "trajectory": trajectory, "final_weights": weights}


def conductance_linearization(adjacency):
    edges = graph_edges(adjacency)
    degree_set = {len(adjacency[vertex]) for vertex in adjacency}
    if len(degree_set) != 1:
        raise ValueError("regular graph required")
    degree = degree_set.pop()
    matrix = []
    for edge in edges:
        row = []
        for other in edges:
            shared = sum(vertex in other for vertex in edge)
            row.append(Q(4, degree) * int(edge == other) - Q(2 * shared, degree * degree))
        matrix.append(row)
    return edges, matrix


def jacobi_eigenvalues(matrix):
    work = [[float(value) for value in row] for row in matrix]
    n = len(work)
    for _ in range(max(1, 180 * n * n)):
        maximum, p, q = 0.0, 0, 0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(work[i][j]) > maximum:
                    maximum, p, q = abs(work[i][j]), i, j
        if maximum < 1e-13:
            break
        tau = (work[q][q] - work[p][p]) / (2 * work[p][q])
        t = (1 if tau >= 0 else -1) / (abs(tau) + sqrt(1 + tau * tau))
        c, s = 1 / sqrt(1 + t * t), t / sqrt(1 + t * t)
        app, aqq, apq = work[p][p], work[q][q], work[p][q]
        for k in range(n):
            if k in (p, q):
                continue
            akp, akq = work[k][p], work[k][q]
            work[k][p] = work[p][k] = c * akp - s * akq
            work[k][q] = work[q][k] = s * akp + c * akq
        work[p][p] = c*c*app - 2*s*c*apq + s*s*aqq
        work[q][q] = s*s*app + 2*s*c*apq + c*c*aqq
        work[p][q] = work[q][p] = 0.0
    return sorted(work[i][i] for i in range(n))


def matrix_vector(matrix, vector):
    return [sum(x * y for x, y in zip(row, vector)) for row in matrix]


def prescribed_flow_packet():
    graphs = {"C6": cycle_graph(6), "Heawood": heawood_graph()}
    out = []
    for name, adjacency in graphs.items():
        degree = len(next(iter(adjacency.values())))
        target = Q(4, degree) - 2
        edges, linearization = conductance_linearization(adjacency)
        spectrum = jacobi_eigenvalues(linearization)
        ones_kernel = matrix_vector(linearization, [Q(1)] * len(edges))
        flow = prescribed_conductance_flow(adjacency)
        out.append({
            "graph": name, "vertices": len(adjacency), "edges": len(edges),
            "degree": degree, "girth": graph_girth(adjacency), "uniform_curvature": target,
            "linearization_spectrum_approx": spectrum,
            "scale_kernel_exact": all(value == 0 for value in ones_kernel),
            "positive_mod_scale": spectrum[0] > -1e-10 and spectrum[1] > 1e-8,
            "trajectory": flow["trajectory"],
            "numerical_decrease": flow["trajectory"][-1]["curvature_l2"] < flow["trajectory"][0]["curvature_l2"],
        })
    return out


def truncated_tree_ball(radius):
    """Finite rooted 3-regular tree ball, showing boundary-degree debt."""
    adjacency = {(): set()}
    frontier = [()]
    for depth in range(radius):
        new = []
        for vertex in frontier:
            children = 3 if not vertex else 2
            for child in range(children):
                target = vertex + (child,)
                adjacency.setdefault(vertex, set()).add(target)
                adjacency[target] = {vertex}
                new.append(target)
        frontier = new
    forman = Counter(4 - len(adjacency[u]) - len(adjacency[v]) for u, v in graph_edges(adjacency))
    return {"radius": radius, "vertices": len(adjacency), "girth": graph_girth(adjacency),
            "degree_distribution": sorted(Counter(map(len, adjacency.values())).items()),
            "forman_distribution": sorted(forman.items()),
            "boundary_vertices": len(frontier)}


def affine_cube_count(group_order, cube_dimension):
    return group_order ** (cube_dimension + 1)


def affine_cube(vertices, increments):
    modulus = 3
    base = tuple(vertices)
    cube = {}
    for bits in product((0, 1), repeat=len(increments)):
        cube[bits] = tuple((base[j] + sum(bits[i] * increments[i][j]
                                         for i in range(len(increments)))) % modulus
                           for j in range(len(base)))
    return cube


def affine_cubical_completion_packet(max_rank=3, max_cube_dimension=4):
    rows = []
    for rank in range(1, max_rank + 1):
        order = 3 ** rank
        counts = [affine_cube_count(order, n) for n in range(max_cube_dimension + 1)]
        sample = affine_cube((0,) * rank, [tuple(int(i == j) for j in range(rank))
                                          for i in range(min(rank, 3))])
        rows.append({
            "rank": rank, "group": f"(Z/3Z)^{rank}", "order": order,
            "cube_counts_n0_to_n4": counts,
            "sample_cube_vertices": [[list(bits), list(value)] for bits, value in sorted(sample.items())],
            "fibrant_one_step_nilspace": True,
            "completion_debt": "adds wrap-around and affine cubes absent from the path-product incidence",
        })
    return rows


def padic_affine_tower(prime=3, levels=4, rank=2, cube_dimension=2):
    rows = []
    for level in range(1, levels + 1):
        order = prime ** (level * rank)
        rows.append({
            "level": level, "group": f"(Z/{prime}^{level}Z)^{rank}", "order": order,
            "affine_cubes": affine_cube_count(order, cube_dimension),
            "transition_fiber": prime ** rank if level > 1 else None,
        })
    return rows


def sp4_lagrangian_curvature(adjacency_matrix):
    adjacency = {i: {j for j, value in enumerate(row) if value}
                 for i, row in enumerate(adjacency_matrix)}
    degrees = {len(row) for row in adjacency.values()}
    if degrees != {12}:
        raise ValueError("expected the (40,12,2,4) graph")
    edges = graph_edges(adjacency)
    forman = Counter(4 - len(adjacency[u]) - len(adjacency[v]) for u, v in edges)
    triangles = sum(1 for a, b, c in combinations(adjacency, 3)
                    if b in adjacency[a] and c in adjacency[a] and c in adjacency[b])
    return {
        "vertices": 40, "edges": len(edges), "degree": 12,
        "girth": graph_girth(adjacency), "triangles": triangles,
        "forman_distribution": sorted(forman.items()),
        "high_girth_formula_applicable": graph_girth(adjacency) >= 6,
        "equivariant_constancy": len(forman) == 1,
    }


__all__ = [
    "Q", "affine_cubical_completion_packet", "box_graph", "conductance_curvatures",
    "conductance_linearization", "cycle_graph", "divisor_box_enumeration", "divisor_box_formula",
    "divisor_box_packet", "graph_edges", "graph_girth", "heawood_graph", "jacobi_eigenvalues",
    "padic_affine_tower", "prescribed_conductance_flow", "prescribed_flow_packet",
    "sp4_lagrangian_curvature", "truncated_tree_ball",
]
