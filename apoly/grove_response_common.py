"""Exact response and oriented Cauchy--Binet utilities for this campaign."""
from __future__ import annotations

from itertools import combinations

from grove_graph_common import Q, components, subset_weight
from grove_information_common import determinant, inverse, matmul, transpose


def submatrix(matrix, rows, columns):
    return tuple(tuple(matrix[i][j] for j in columns) for i in rows)


def incidence(vertices, edges):
    position = {vertex: index for index, vertex in enumerate(vertices)}
    rows = [[Q(0) for _ in edges] for _ in vertices]
    for column, (left, right, _) in enumerate(edges):
        rows[position[left]][column] = Q(1)
        rows[position[right]][column] = Q(-1)
    return tuple(tuple(row) for row in rows)


def laplacian(vertices, edges):
    inc = incidence(vertices, edges)
    weighted = tuple(tuple(inc[i][e] * Q(edges[e][2]) for e in range(len(edges))) for i in range(len(vertices)))
    return matmul(weighted, transpose(inc))


def response(vertices, edges, boundary):
    boundary = tuple(boundary)
    interior_vertices = tuple(vertex for vertex in vertices if vertex not in boundary)
    position = {vertex: index for index, vertex in enumerate(vertices)}
    b = tuple(position[vertex] for vertex in boundary)
    interior = tuple(position[vertex] for vertex in interior_vertices)
    value = laplacian(vertices, edges)
    lbb = submatrix(value, b, b)
    if not interior:
        return lbb
    lbi = submatrix(value, b, interior)
    lii = submatrix(value, interior, interior)
    lib = submatrix(value, interior, b)
    correction = matmul(matmul(lbi, inverse(lii)), lib)
    return tuple(tuple(lbb[i][j] - correction[i][j] for j in range(len(b))) for i in range(len(b)))


def signed_forest_terms(vertices, edges, boundary, row_ports, column_ports):
    """Cauchy--Binet expansion of det L[I+P,I+Q]."""
    position = {vertex: index for index, vertex in enumerate(vertices)}
    interior = tuple(vertex for vertex in vertices if vertex not in boundary)
    row_vertices = interior + tuple(row_ports)
    column_vertices = interior + tuple(column_ports)
    row_indices = tuple(position[vertex] for vertex in row_vertices)
    column_indices = tuple(position[vertex] for vertex in column_vertices)
    inc = incidence(vertices, edges)
    size = len(row_indices)
    terms = []
    for chosen in combinations(range(len(edges)), size):
        left = determinant(submatrix(inc, row_indices, chosen))
        right = determinant(submatrix(inc, column_indices, chosen))
        coefficient = left * right
        if coefficient:
            acyclic, blocks = components(vertices, edges, chosen)
            terms.append({
                "edges": chosen,
                "coefficient": int(coefficient),
                "weight": subset_weight(edges, chosen),
                "acyclic": acyclic,
                "components": blocks,
            })
    return tuple(terms)


def evaluate_terms(terms):
    return sum((Q(term["coefficient"]) * term["weight"] for term in terms), Q(0))
