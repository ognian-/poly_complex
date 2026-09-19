#!/usr/bin/env python3
"""Exact finite calculations used by Theory 197.

Only the Bakry--Emery root display uses floating approximations, and each
displayed value is accompanied by an exact characteristic polynomial and a
rational Sturm-isolating interval.
"""
from __future__ import annotations

from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import atan2, ceil, cos, floor, gcd, sin, sqrt


Q = Fraction


def lcm(a, b):
    return a * b // gcd(a, b)


def matrix_mul(left, right):
    return [
        [sum(left[i][k] * right[k][j] for k in range(len(right)))
         for j in range(len(right[0]))]
        for i in range(len(left))
    ]


def matrix_add(left, right, sign=1):
    return [[x + sign * y for x, y in zip(a, b)] for a, b in zip(left, right)]


def matrix_transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matrix_inverse(matrix):
    n = len(matrix)
    work = [list(map(Q, row)) + [Q(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for column in range(n):
        pivot = next(row for row in range(column, n) if work[row][column])
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [value / scale for value in work[column]]
        for row in range(n):
            if row == column or not work[row][column]:
                continue
            scale = work[row][column]
            work[row] = [x - scale * y for x, y in zip(work[row], work[column])]
    return [row[n:] for row in work]


def matrix_power(matrix, exponent):
    n = len(matrix)
    result = [[int(i == j) for j in range(n)] for i in range(n)]
    base = matrix
    while exponent:
        if exponent & 1:
            result = matrix_mul(result, base)
        base = matrix_mul(base, base)
        exponent //= 2
    return result


def characteristic_polynomial(matrix):
    """Faddeev--LeVerrier coefficients, highest degree first."""
    n = len(matrix)
    coefficients = [Q(1)]
    powers = [None] + [matrix_power(matrix, power) for power in range(1, n + 1)]
    traces = [None] + [sum(powers[power][i][i] for i in range(n))
                       for power in range(1, n + 1)]
    for k in range(1, n + 1):
        value = -sum(coefficients[k - i] * traces[i] for i in range(1, k + 1)) / k
        coefficients.append(value)
    return coefficients


def polynomial_trim(polynomial):
    polynomial = list(polynomial)
    while polynomial and polynomial[0] == 0:
        polynomial.pop(0)
    return polynomial or [Q(0)]


def polynomial_derivative(polynomial):
    degree = len(polynomial) - 1
    return [polynomial[i] * (degree - i) for i in range(degree)] or [Q(0)]


def polynomial_value(polynomial, value):
    result = Q(0)
    for coefficient in polynomial:
        result = result * value + coefficient
    return result


def polynomial_divmod(dividend, divisor):
    dividend = polynomial_trim(dividend)
    divisor = polynomial_trim(divisor)
    if divisor == [0]:
        raise ZeroDivisionError
    quotient = [Q(0)] * max(1, len(dividend) - len(divisor) + 1)
    remainder = dividend[:]
    while remainder != [0] and len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        coefficient = remainder[0] / divisor[0]
        quotient[len(quotient) - shift - 1] = coefficient
        subtractor = [coefficient * value for value in divisor] + [Q(0)] * shift
        remainder = polynomial_trim([x - y for x, y in zip(remainder, subtractor)])
    return polynomial_trim(quotient), remainder


def sturm_sequence(polynomial):
    sequence = [polynomial_trim(polynomial), polynomial_trim(polynomial_derivative(polynomial))]
    while sequence[-1] != [0]:
        _, remainder = polynomial_divmod(sequence[-2], sequence[-1])
        if remainder == [0]:
            break
        sequence.append([-value for value in remainder])
    return sequence


def sign_variations(sequence, value):
    signs = []
    for polynomial in sequence:
        evaluated = polynomial_value(polynomial, value)
        if evaluated:
            signs.append(1 if evaluated > 0 else -1)
    return sum(left != right for left, right in zip(signs, signs[1:]))


def root_count(sequence, left, right):
    return sign_variations(sequence, left) - sign_variations(sequence, right)


def jacobi_eigenvalues(matrix):
    work = [[float(value) for value in row] for row in matrix]
    n = len(work)
    for _ in range(max(1, 160 * n * n)):
        maximum = 0.0
        p = q = 0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(work[i][j]) > maximum:
                    maximum = abs(work[i][j])
                    p, q = i, j
        if maximum < 1e-14:
            break
        angle = 0.5 * atan2(2 * work[p][q], work[q][q] - work[p][p])
        c, s = cos(angle), sin(angle)
        app, aqq, apq = work[p][p], work[q][q], work[p][q]
        for k in range(n):
            if k in (p, q):
                continue
            akp, akq = work[k][p], work[k][q]
            work[k][p] = work[p][k] = c * akp - s * akq
            work[k][q] = work[q][k] = s * akp + c * akq
        work[p][p] = c * c * app - 2 * s * c * apq + s * s * aqq
        work[q][q] = s * s * app + 2 * s * c * apq + c * c * aqq
        work[p][q] = work[q][p] = 0.0
    return sorted(work[i][i] for i in range(n))


def isolate_lowest_root(matrix, denominator=10 ** 8):
    polynomial = characteristic_polynomial(matrix)
    sequence = sturm_sequence(polynomial)
    estimate = jacobi_eigenvalues(matrix)[0]
    left = Q(floor(estimate * denominator) - 2, denominator)
    right = Q(ceil(estimate * denominator) + 2, denominator)
    lower_bound = min(
        matrix[i][i] - sum(abs(matrix[i][j]) for j in range(len(matrix)) if j != i)
        for i in range(len(matrix))
    ) - 1
    while not (root_count(sequence, lower_bound, left) == 0 and
               root_count(sequence, left, right) == 1):
        left -= Q(1, denominator)
        right += Q(1, denominator)
    return {
        "characteristic_polynomial": polynomial,
        "isolating_interval": [left, right],
        "root_count_in_interval": root_count(sequence, left, right),
        "roots_strictly_below": root_count(sequence, lower_bound, left),
        "approximation": estimate,
    }


def box_graph(shape):
    vertices = list(product(*(range(size) for size in shape)))
    adjacency = {vertex: [] for vertex in vertices}
    for vertex in vertices:
        for axis, size in enumerate(shape):
            for step in (-1, 1):
                neighbor = list(vertex)
                neighbor[axis] += step
                neighbor = tuple(neighbor)
                if 0 <= neighbor[axis] < size:
                    adjacency[vertex].append(neighbor)
    edges = [(u, v) for u in vertices for v in adjacency[u] if u < v]
    return vertices, adjacency, edges


def graph_distance(left, right):
    return sum(abs(x - y) for x, y in zip(left, right))


def connected_components(adjacency):
    unseen = set(adjacency)
    components = []
    while unseen:
        seed = min(unseen)
        queue = deque([seed])
        unseen.remove(seed)
        component = []
        while queue:
            vertex = queue.popleft()
            component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    queue.append(neighbor)
        components.append(sorted(component))
    return components


def forman_curvature(adjacency, edge):
    left, right = edge
    return 4 - len(adjacency[left]) - len(adjacency[right])


def min_cost_transport(source_supply, target_demand, costs):
    """Exact integer min-cost flow on a small complete bipartite graph."""
    left_count, right_count = len(source_supply), len(target_demand)
    node_count = 2 + left_count + right_count
    source, sink = 0, node_count - 1
    graph = [[] for _ in range(node_count)]

    def add_edge(left, right, capacity, cost):
        graph[left].append([right, capacity, cost, len(graph[right])])
        graph[right].append([left, 0, -cost, len(graph[left]) - 1])

    for index, supply in enumerate(source_supply):
        add_edge(source, 1 + index, supply, 0)
    for i in range(left_count):
        for j in range(right_count):
            add_edge(1 + i, 1 + left_count + j, 10 ** 9, costs[i][j])
    for index, demand in enumerate(target_demand):
        add_edge(1 + left_count + index, sink, demand, 0)

    total_cost = 0
    for _ in range(sum(source_supply)):
        distance = [10 ** 9] * node_count
        predecessor = [None] * node_count
        distance[source] = 0
        for _pass in range(node_count):
            changed = False
            for left in range(node_count):
                if distance[left] == 10 ** 9:
                    continue
                for edge_index, edge in enumerate(graph[left]):
                    right, capacity, cost, _reverse = edge
                    if capacity and distance[right] > distance[left] + cost:
                        distance[right] = distance[left] + cost
                        predecessor[right] = (left, edge_index)
                        changed = True
            if not changed:
                break
        vertex = sink
        while vertex != source:
            left, edge_index = predecessor[vertex]
            edge = graph[left][edge_index]
            edge[1] -= 1
            graph[vertex][edge[3]][1] += 1
            vertex = left
        total_cost += distance[sink]
    return total_cost


def ollivier_curvature(adjacency, edge, idleness=Q(0)):
    left, right = edge
    left_neighbors, right_neighbors = adjacency[left], adjacency[right]
    denominators = [idleness.denominator]
    if idleness != 1:
        denominators += [((1 - idleness) / len(left_neighbors)).denominator,
                         ((1 - idleness) / len(right_neighbors)).denominator]
    scale = 1
    for denominator in denominators:
        scale = lcm(scale, denominator)
    left_points = [left] + left_neighbors
    right_points = [right] + right_neighbors
    left_mass = [int(idleness * scale)] + [int((1 - idleness) * scale / len(left_neighbors))] * len(left_neighbors)
    right_mass = [int(idleness * scale)] + [int((1 - idleness) * scale / len(right_neighbors))] * len(right_neighbors)
    cost = min_cost_transport(
        left_mass,
        right_mass,
        [[graph_distance(x, y) for y in right_points] for x in left_points],
    )
    return Q(scale - cost, scale)


def gamma2_matrix(shape, vertex, dimension=None):
    """Return the exact reduced matrix whose least eigenvalue is K_N(vertex)."""
    vertices, adjacency, _edges = box_graph(shape)
    neighbors = adjacency[vertex]
    ball = set(neighbors)
    for neighbor in neighbors:
        ball.update(adjacency[neighbor])
    ball.discard(vertex)
    variables = neighbors + sorted(ball - set(neighbors))
    index = {point: i for i, point in enumerate(variables)}
    total, degree = len(variables), len(neighbors)

    def quadratic(values):
        def value(point):
            return Q(0) if point == vertex else values[index[point]]

        def laplacian(point):
            return sum(value(neighbor) - value(point) for neighbor in adjacency[point])

        def gamma(point):
            return sum((value(neighbor) - value(point)) ** 2
                       for neighbor in adjacency[point]) / 2

        gamma2 = (
            sum(gamma(neighbor) - gamma(vertex) for neighbor in neighbors) / 2
            - sum((value(neighbor) - value(vertex)) *
                  (laplacian(neighbor) - laplacian(vertex)) for neighbor in neighbors) / 2
        )
        if dimension is not None:
            gamma2 -= laplacian(vertex) ** 2 / dimension
        return gamma2

    basis = [[Q(i == j) for i in range(total)] for j in range(total)]
    diagonal = [quadratic(vector) for vector in basis]
    matrix = [[Q(0) for _ in range(total)] for _ in range(total)]
    for i in range(total):
        matrix[i][i] = diagonal[i]
        for j in range(i + 1, total):
            vector = [basis[i][k] + basis[j][k] for k in range(total)]
            matrix[i][j] = matrix[j][i] = (
                quadratic(vector) - diagonal[i] - diagonal[j]
            ) / 2
    head = [row[:degree] for row in matrix[:degree]]
    if total > degree:
        cross = [row[degree:] for row in matrix[:degree]]
        tail = [row[degree:] for row in matrix[degree:]]
        schur = matrix_add(
            head,
            matrix_mul(matrix_mul(cross, matrix_inverse(tail)), matrix_transpose(cross)),
            sign=-1,
        )
    else:
        schur = head
    # Gamma_x = 1/2 times the identity on neighbor variables.
    return [[2 * value for value in row] for row in schur]


def vertex_orbit_key(shape, vertex):
    return tuple(sorted(min(coordinate, size - 1 - coordinate)
                        for coordinate, size in zip(vertex, shape)))


def rdic_curvature_packet():
    boxes = []
    for dimension in (1, 2, 3):
        shape = (3,) * dimension
        vertices, adjacency, edges = box_graph(shape)
        forman = Counter(forman_curvature(adjacency, edge) for edge in edges)
        ollivier = Counter(ollivier_curvature(adjacency, edge, Q(0)) for edge in edges)
        lazy = Counter(ollivier_curvature(adjacency, edge, Q(1, 2)) for edge in edges)
        orbit_vertices = {}
        for vertex in vertices:
            orbit_vertices.setdefault(vertex_orbit_key(shape, vertex), vertex)
        gamma = []
        for orbit, vertex in sorted(orbit_vertices.items()):
            infinite_matrix = gamma2_matrix(shape, vertex, None)
            fractional_matrix = gamma2_matrix(shape, vertex, Q(3, 2))
            gamma.append({
                "orbit": orbit,
                "representative": vertex,
                "degree": len(adjacency[vertex]),
                "CD_infinity": isolate_lowest_root(infinite_matrix),
                "CD_three_halves": isolate_lowest_root(fractional_matrix),
            })
        boxes.append({
            "dimension": dimension,
            "shape": shape,
            "vertices": len(vertices),
            "edges": len(edges),
            "forman_distribution": sorted(forman.items()),
            "ollivier_nonlazy_distribution": sorted(ollivier.items()),
            "ollivier_half_lazy_distribution": sorted(lazy.items()),
            "bakry_emery_vertex_orbits": gamma,
        })
    return boxes


def weighted_forman_flow(shape, steps=5, step_size=0.02, sign=-1):
    vertices, adjacency, edges = box_graph(shape)
    incidence = {vertex: [] for vertex in vertices}
    for index, (left, right) in enumerate(edges):
        incidence[left].append(index)
        incidence[right].append(index)
    weights = [1.0] * len(edges)
    trajectory = []
    for step in range(steps + 1):
        curvature = []
        for index, (left, right) in enumerate(edges):
            value = 2.0
            value -= sum(sqrt(weights[index] / weights[other])
                         for other in incidence[left] if other != index)
            value -= sum(sqrt(weights[index] / weights[other])
                         for other in incidence[right] if other != index)
            curvature.append(value)
        mean = sum(curvature) / len(curvature)
        variance = sum((value - mean) ** 2 for value in curvature) / len(curvature)
        trajectory.append({
            "step": step,
            "mean_curvature": mean,
            "curvature_variance": variance,
            "minimum_curvature": min(curvature),
            "maximum_curvature": max(curvature),
            "minimum_weight": min(weights),
            "maximum_weight": max(weights),
            "total_weight": sum(weights),
        })
        if step == steps:
            break
        weights = [weight * (1 + sign * step_size * (value - mean))
                   for weight, value in zip(weights, curvature)]
        renormalization = len(weights) / sum(weights)
        weights = [weight * renormalization for weight in weights]
    return trajectory


def base_p_digits(number, prime):
    if number == 0:
        return [0]
    digits = []
    while number:
        digits.append(number % prime)
        number //= prime
    return digits


def p_adic_weight(number, prime):
    q = prime * prime
    return Q(prime, q - 1) * sum(Q(digit, prime ** index)
                                 for index, digit in enumerate(base_p_digits(number, prime)))


def carry_vector(left, right, prime):
    left_digits, right_digits = base_p_digits(left, prime), base_p_digits(right, prime)
    length = max(len(left_digits), len(right_digits))
    carry = 0
    vector = []
    for index in range(length + 1):
        a = left_digits[index] if index < len(left_digits) else 0
        b = right_digits[index] if index < len(right_digits) else 0
        total = a + b + carry
        carry = total // prime
        vector.append(carry)
    while vector and vector[-1] == 0:
        vector.pop()
    return vector


def weighted_carry_defect(left, right, prime):
    carries = carry_vector(left, right, prime)
    return sum(Q(carry, prime ** index) for index, carry in enumerate(carries))


def verify_weighted_carry(limit=80, primes=(2, 3, 5, 7)):
    failures = []
    examples = []
    for prime in primes:
        for left in range(limit + 1):
            for right in range(limit + 1):
                defect = p_adic_weight(left, prime) + p_adic_weight(right, prime) - p_adic_weight(left + right, prime)
                predicted = weighted_carry_defect(left, right, prime)
                if defect != predicted:
                    failures.append([prime, left, right, defect, predicted])
        examples.append({
            "prime": prime,
            "left": prime - 1,
            "right": 1,
            "carries": carry_vector(prime - 1, 1, prime),
            "defect": weighted_carry_defect(prime - 1, 1, prime),
        })
    return {"limit": limit, "primes": list(primes), "failures": failures, "examples": examples}


def adjacency_from_edges(vertex_count, edges):
    matrix = [[0] * vertex_count for _ in range(vertex_count)]
    adjacency = {vertex: [] for vertex in range(vertex_count)}
    for left, right in edges:
        matrix[left][right] = matrix[right][left] = 1
        adjacency[left].append(right)
        adjacency[right].append(left)
    return matrix, adjacency


def gm_switching_witness():
    original_edges = [(1, 5), (1, 6), (2, 4), (2, 5), (3, 4), (3, 6)]
    switched_edges = [(0, 4), (0, 5), (0, 6), (1, 4), (2, 6), (3, 5)]
    original, original_adjacency = adjacency_from_edges(7, original_edges)
    switched, switched_adjacency = adjacency_from_edges(7, switched_edges)
    half = Q(1, 2)
    block = [[half if i != j else -half for j in range(4)] for i in range(4)]
    conjugator = [[Q(0) for _ in range(7)] for _ in range(7)]
    for i in range(4):
        for j in range(4):
            conjugator[i][j] = block[i][j]
    for i in range(4, 7):
        conjugator[i][i] = 1
    conjugated = matrix_mul(matrix_mul(conjugator, original), conjugator)
    return {
        "switching_set": [0, 1, 2, 3],
        "original_edges": original_edges,
        "switched_edges": switched_edges,
        "conjugator": conjugator,
        "conjugator_square_identity": matrix_mul(conjugator, conjugator) == [[int(i == j) for j in range(7)] for i in range(7)],
        "conjugation_exact": conjugated == switched,
        "characteristic_polynomial_original": characteristic_polynomial(original),
        "characteristic_polynomial_switched": characteristic_polynomial(switched),
        "degree_profile_original": sorted(map(len, original_adjacency.values())),
        "degree_profile_switched": sorted(map(len, switched_adjacency.values())),
        "components_original": connected_components(original_adjacency),
        "components_switched": connected_components(switched_adjacency),
    }


def formal_cube_signature(maximum_dimension=6):
    rows = []
    for dimension in range(1, maximum_dimension + 1):
        points = list(product((0, 1), repeat=dimension))

        def labels(point, kind):
            result = []
            for index in range(dimension + 1):
                current = point[index] if index < dimension else 0
                previous = point[index - 1] if index else 1
                value = current or not previous
                if kind == "D" and index == dimension:
                    value = True
                if value:
                    result.append(index)
            return tuple(result)

        def degenerable(kind):
            for index in range(dimension):
                values = {}
                for point in points:
                    key = point[:index] + point[index + 1:]
                    union = (index in labels(point, kind) or
                             index + 1 in labels(point, kind))
                    values.setdefault(key, set()).add(union)
                if any(len(value) != 1 for value in values.values()):
                    return False
            return True

        c_values = [labels(point, "C") for point in points]
        d_values = [labels(point, "D") for point in points]
        rows.append({
            "dimension": dimension,
            "C_degenerable": degenerable("C"),
            "D_degenerable": degenerable("D"),
            "C_distinct_labels": len(set(c_values)),
            "D_distinct_labels": len(set(d_values)),
            "C_contains_full_label": tuple(range(dimension + 1)) in c_values,
            "D_contains_full_label": tuple(range(dimension + 1)) in d_values,
        })
    return rows


__all__ = [
    "Q", "base_p_digits", "box_graph", "characteristic_polynomial",
    "formal_cube_signature", "forman_curvature", "gamma2_matrix",
    "gm_switching_witness", "isolate_lowest_root", "ollivier_curvature",
    "p_adic_weight", "rdic_curvature_packet", "verify_weighted_carry",
    "weighted_carry_defect", "weighted_forman_flow",
]
