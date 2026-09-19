#!/usr/bin/env python3
"""Independent exact finite mathematics for Theory 199."""
from __future__ import annotations

import itertools
import math
from collections import Counter, deque
from fractions import Fraction


def Q(numerator, denominator=1):
    return Fraction(numerator, denominator)


def divisor_box_formula(dimension):
    distribution = []
    for middle in range(dimension):
        curvature = 3 - 2 * dimension - 2 * middle
        multiplicity = dimension * 2 ** (dimension - middle) * math.comb(dimension - 1, middle)
        distribution.append((curvature, multiplicity))
    distribution.sort()
    edges = 2 * dimension * 3 ** (dimension - 1)
    mean = sum(Q(curvature * count, edges) for curvature, count in distribution)
    variance = sum(Q((curvature - mean) ** 2 * count, edges) for curvature, count in distribution)
    return {
        "dimension": dimension,
        "vertices": 3 ** dimension,
        "edges": edges,
        "distribution": distribution,
        "mean": mean,
        "variance": variance,
    }


def divisor_box_enumeration(dimension):
    vertices = tuple(itertools.product(range(3), repeat=dimension))
    degree = {}
    for vertex in vertices:
        degree[vertex] = sum((1 if value in (0, 2) else 2) for value in vertex)
    edges = []
    for vertex in vertices:
        for axis in range(dimension):
            if vertex[axis] < 2:
                target = list(vertex)
                target[axis] += 1
                edges.append((vertex, tuple(target)))
    distribution = Counter(4 - degree[left] - degree[right] for left, right in edges)
    total = len(edges)
    mean = sum(Q(value * count, total) for value, count in distribution.items())
    variance = sum(Q((value - mean) ** 2 * count, total) for value, count in distribution.items())
    return {
        "dimension": dimension,
        "vertices": len(vertices),
        "edges": total,
        "distribution": sorted(distribution.items()),
        "mean": mean,
        "variance": variance,
    }


def bass_serre_packet(left_order=2, right_order=3):
    c0_left = Q(1, left_order)
    c0_right = Q(1, right_order)
    c0 = c0_left + c0_right
    c1 = Q(1)
    euler = c0 - c1
    infinite = not (left_order == right_order == 1)
    b0 = Q(0) if infinite else Q(1)
    b1 = b0 - euler
    return {
        "group": f"C_{left_order}*C_{right_order}",
        "quotient_vertices": 2,
        "quotient_edges": 1,
        "vertex_stabilizers": [left_order, right_order],
        "edge_stabilizer": 1,
        "ordinary_chain_degrees": [0, 1],
        "chain_trace_dimensions": {"C0": c0, "C1": c1},
        "cellular_euler": euler,
        "free_product_betti": {"b0": b0, "b1": b1, "higher": 0},
        "bare_quotient_euler": 1,
        "forgotten_euler_residual": Q(1) - euler,
    }


def free_product_family(max_order=8):
    return [bass_serre_packet(m, n) for m in range(2, max_order + 1)
            for n in range(2, max_order + 1)]


def psl2_index_six_packet():
    base = bass_serre_packet(2, 3)
    index = 6
    cover_euler = index * base["cellular_euler"]
    free_rank = 1 - cover_euler
    return {
        "quotient": "C2*C3 -> C2xC3",
        "index": index,
        "kernel_torsion_free": True,
        "kernel_euler": cover_euler,
        "kernel_free_rank": free_rank,
        "l2_scaling": index * base["free_product_betti"]["b1"],
    }


def finite_action_groupoid_packet():
    # C2 fixes f and exchanges a,b.
    points = ("f", "a", "b")
    action = {
        "1": {"f": "f", "a": "a", "b": "b"},
        "s": {"f": "f", "a": "b", "b": "a"},
    }
    arrows = [(g, x, action[g][x]) for g in action for x in points]
    orbits = (("f",), ("a", "b"))
    stabilizers = {x: sum(action[g][x] == x for g in action) for x in points}
    representatives = [orbit[0] for orbit in orbits]
    groupoid_cardinality = sum(Q(1, stabilizers[x]) for x in representatives)
    return {
        "group": "C2",
        "points": points,
        "action": action,
        "arrows": arrows,
        "orbits": orbits,
        "stabilizer_orders": stabilizers,
        "groupoid_cardinality": groupoid_cardinality,
        "orbit_stabilizer_check": groupoid_cardinality == Q(len(points), len(action)),
    }


def _bits(number):
    return tuple((number >> shift) & 1 for shift in range(3))


def _dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % 2


def _rank_mod2(rows):
    rows = [sum(bit << column for column, bit in enumerate(row)) for row in rows]
    rank = 0
    for column in range(3):
        pivot = next((index for index in range(rank, len(rows)) if rows[index] & (1 << column)), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for index in range(len(rows)):
            if index != rank and rows[index] & (1 << column):
                rows[index] ^= rows[rank]
        rank += 1
    return rank


def _mat_vec(matrix, vector):
    return tuple(sum(matrix[row][column] * vector[column] for column in range(3)) % 2
                 for row in range(3))


def _inverse_mod2(matrix):
    rows = []
    for row in range(3):
        left = sum(matrix[row][column] << column for column in range(3))
        rows.append(left | (1 << (3 + row)))
    for column in range(3):
        pivot = next(index for index in range(column, 3) if rows[index] & (1 << column))
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for index in range(3):
            if index != column and rows[index] & (1 << column):
                rows[index] ^= rows[column]
    return tuple(tuple((rows[row] >> (3 + column)) & 1 for column in range(3)) for row in range(3))


def _transpose(matrix):
    return tuple(tuple(matrix[column][row] for column in range(3)) for row in range(3))


def fano_building_packet():
    vectors = tuple(_bits(number) for number in range(1, 8))
    points = tuple(f"p{number}" for number in range(1, 8))
    lines = tuple(f"l{number}" for number in range(1, 8))
    point_vector = dict(zip(points, vectors))
    line_covector = dict(zip(lines, vectors))
    incidence = tuple(sorted((point, line) for point in points for line in lines
                             if _dot(point_vector[point], line_covector[line]) == 0))
    bases = []
    for triple in itertools.combinations(points, 3):
        if _rank_mod2([point_vector[point] for point in triple]) == 3:
            bases.append(triple)
    apartments = []
    for basis in bases:
        apartment_lines = []
        for pair in itertools.combinations(basis, 2):
            line = next(line for line in lines
                        if all(_dot(point_vector[point], line_covector[line]) == 0 for point in pair))
            apartment_lines.append(line)
        apartment_vertices = frozenset(basis + tuple(apartment_lines))
        apartment_edges = frozenset((point, line) for point, line in incidence
                                    if point in apartment_vertices and line in apartment_vertices)
        apartments.append({"points": tuple(sorted(basis)), "lines": tuple(sorted(apartment_lines)),
                           "vertices": apartment_vertices, "edges": apartment_edges})
    # Unordered bases are unique apartments over F2.
    vertex_overlap = Counter()
    edge_overlap = Counter()
    for left, right in itertools.combinations(apartments, 2):
        vertex_overlap[len(left["vertices"] & right["vertices"])] += 1
        edge_overlap[len(left["edges"] & right["edges"])] += 1
    matrices = []
    for bits in itertools.product(range(2), repeat=9):
        matrix = tuple(tuple(bits[3 * row + column] for column in range(3)) for row in range(3))
        if _rank_mod2(matrix) == 3:
            matrices.append(matrix)
    incidence_set = set(incidence)
    automorphism_checks = []
    apartment_sets = {apartment["vertices"] for apartment in apartments}
    for matrix in matrices:
        inverse_transpose = _transpose(_inverse_mod2(matrix))
        point_map = {point: points[vectors.index(_mat_vec(matrix, point_vector[point]))]
                     for point in points}
        line_map = {line: lines[vectors.index(_mat_vec(inverse_transpose, line_covector[line]))]
                    for line in lines}
        image_incidence = {(point_map[point], line_map[line]) for point, line in incidence}
        automorphism_checks.append(
            image_incidence == incidence_set
            and all(frozenset(point_map.get(vertex, line_map.get(vertex)) for vertex in apartment["vertices"])
                    in apartment_sets for apartment in apartments)
        )
    # Find two chamber-overlapping apartments and an overlap-inconsistent local automorphism.
    horn = None
    for left_index, right_index in itertools.combinations(range(len(apartments)), 2):
        shared_edges = apartments[left_index]["edges"] & apartments[right_index]["edges"]
        if not shared_edges:
            continue
        matrix = next(matrix for matrix in matrices if matrix != ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        inverse_transpose = _transpose(_inverse_mod2(matrix))
        point_map = {point: points[vectors.index(_mat_vec(matrix, point_vector[point]))]
                     for point in points}
        line_map = {line: lines[vectors.index(_mat_vec(inverse_transpose, line_covector[line]))]
                    for line in lines}
        mismatch = sum((point_map[point], line_map[line]) != (point, line)
                       for point, line in shared_edges)
        if mismatch:
            horn = {"left": left_index, "right": right_index,
                    "shared_chambers": len(shared_edges), "overlap_mismatches": mismatch}
            break
    apartment_edge_frequency = Counter(edge for apartment in apartments for edge in apartment["edges"])
    return {
        "field": "F2",
        "type": "A2 spherical building",
        "points": points,
        "lines": lines,
        "incidence": incidence,
        "point_degrees": {point: sum(edge[0] == point for edge in incidence) for point in points},
        "line_degrees": {line: sum(edge[1] == line for edge in incidence) for line in lines},
        "apartments": [{"points": row["points"], "lines": row["lines"],
                         "edges": tuple(sorted(row["edges"]))} for row in apartments],
        "vertex_overlap_distribution": sorted(vertex_overlap.items()),
        "edge_overlap_distribution": sorted(edge_overlap.items()),
        "apartment_edge_frequency": sorted(Counter(apartment_edge_frequency.values()).items()),
        "type_preserving_automorphisms": len(matrices),
        "all_automorphisms_preserve_incidence_and_apartments": all(automorphism_checks),
        "inconsistent_overlap_horn": horn,
    }


def fano_spectral_packet():
    building = fano_building_packet()
    # N N^T = 2I+J is an exact projective-plane identity.
    points, lines = building["points"], building["lines"]
    incidence = set(tuple(edge) for edge in building["incidence"])
    N = [[int((point, line) in incidence) for line in lines] for point in points]
    gram = [[sum(N[i][k] * N[j][k] for k in range(7)) for j in range(7)] for i in range(7)]
    expected = [[3 if i == j else 1 for j in range(7)] for i in range(7)]
    # One-spike scalar consistency test.
    values = [Q(1)] + [Q(0)] * 13
    mean = sum(values, Q(0)) / 14
    distance_squared = sum((value - mean) ** 2 for value in values)
    energy = Q(3)  # the spike has exactly three incident edges
    return {
        "incidence_gram": gram,
        "gram_identity": gram == expected,
        "adjacency_spectrum_exact": [["3", 1], ["sqrt(2)", 6], ["-sqrt(2)", 6], ["-3", 1]],
        "laplacian_spectrum_exact": [["0", 1], ["3-sqrt(2)", 6], ["3+sqrt(2)", 6], ["6", 1]],
        "poincare_gap": "3-sqrt(2)",
        "spike_test": {"energy": energy, "distance_to_constants_squared": distance_squared,
                       "rayleigh_quotient": energy / distance_squared,
                       "passes_gap_numerically": float(energy / distance_squared) >= 3 - math.sqrt(2)},
        "scope": "scalar linearized consistency on the finite incidence graph",
        "not": "stability of building morphisms or approximate Margulis superrigidity",
    }


def cartan_defect_packet():
    return {
        "chamber": "a1>=a2>=a3, a1+a2+a3=0",
        "standard": {"rho": "identity", "L": "identity", "defect": [0, 0, 0]},
        "contragredient": {"rho": "g |-> (g^-1)^T", "L": "(a1,a2,a3)|->(-a3,-a2,-a1)",
                           "defect": [0, 0, 0]},
        "wrong_zero_map_ray": {"ray": "diag(exp(t),1,exp(-t))", "L": "0",
                               "defect_norm": "sqrt(2)|t|", "bounded": False},
        "guard": "bounded Cartan defect is not sufficient for superrigidity",
    }


def building_ball_packet(prime, radius):
    if prime < 2 or radius < 0:
        raise ValueError("prime>=2 and radius>=0 required")
    shells = [1]
    for depth in range(1, radius + 1):
        shells.append((prime + 1) * prime ** (depth - 1))
    vertices = sum(shells)
    return {
        "prime": prime,
        "radius": radius,
        "valence": prime + 1,
        "shells": shells,
        "vertices": vertices,
        "edges": vertices - 1,
        "neighbor_parameterization": f"P1(F_{prime})",
    }


def padic_building_family():
    return [building_ball_packet(prime, radius) for prime in (2, 3, 5, 7)
            for radius in range(5)]


def valuation_cartan_packet(number):
    original = number
    factors = []
    prime = 2
    while prime * prime <= number:
        exponent = 0
        while number % prime == 0:
            number //= prime
            exponent += 1
        if exponent:
            factors.append((prime, exponent))
        prime += 1
    if number > 1:
        factors.append((number, 1))
    return {
        "number": original,
        "valuations": factors,
        "log_identity": "+".join(f"{exponent}*log({prime})" for prime, exponent in factors),
        "reconstruction": math.prod(prime ** exponent for prime, exponent in factors),
    }


def distance_to_set(node, targets, adjacency):
    queue = deque([(node, 0)])
    seen = {node}
    while queue:
        current, distance = queue.popleft()
        if current in targets:
            return distance
        for neighbor in adjacency[current]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, distance + 1))
    return None


__all__ = [
    "Q", "bass_serre_packet", "building_ball_packet", "cartan_defect_packet",
    "distance_to_set", "divisor_box_enumeration", "divisor_box_formula",
    "fano_building_packet", "fano_spectral_packet", "finite_action_groupoid_packet",
    "free_product_family", "padic_building_family", "psl2_index_six_packet",
    "valuation_cartan_packet",
]
