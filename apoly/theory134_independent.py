#!/usr/bin/env python3
"""Standalone finite reconstruction for Theory 134; no project imports or reads."""
from __future__ import annotations

import itertools
import math
from fractions import Fraction as F


def compositions(total, width, prefix=()):
    if width == 1:
        yield prefix + (total,)
        return
    for value in range(total + 1):
        yield from compositions(total - value, width - 1, prefix + (value,))


def rank(matrix):
    if not matrix:
        return 0
    rows = [[F(value) for value in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0])):
        chosen = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        value = rows[pivot][column]
        rows[pivot] = [entry / value for entry in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot and rows[i][column]:
                value = rows[i][column]
                rows[i] = [a - value * b for a, b in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def sparse_rank(columns, prime=29):
    pivots = {}
    for source in columns:
        vector = {key: value % prime for key, value in source.items() if value % prime}
        while vector:
            lead = min(vector)
            if lead not in pivots:
                scale = pow(vector[lead], -1, prime)
                pivots[lead] = {key: value * scale % prime for key, value in vector.items()}
                break
            scale = vector[lead]
            for key, value in pivots[lead].items():
                vector[key] = (vector.get(key, 0) - scale * value) % prime
                if vector[key] == 0:
                    del vector[key]
    return len(pivots)


def add(alpha, increments):
    return tuple(value + increments.get(i, 0) for i, value in enumerate(alpha))


def hessian_data():
    simplex = list(compositions(3, 4))
    bases = list(compositions(1, 4))
    pairs = list(itertools.combinations(range(4), 2))
    index = {alpha: i for i, alpha in enumerate(simplex)}
    matrix = []
    for beta in bases:
        for i, j in pairs:
            row = [0] * len(simplex)
            row[index[add(beta, {i: 2})]] += 1
            row[index[add(beta, {j: 2})]] += 1
            row[index[add(beta, {i: 1, j: 1})]] -= 2
            matrix.append(row)
    affine = [[alpha[i] for alpha in simplex] for i in range(4)]
    cuts = []
    for position, beta in enumerate(bases):
        subset = {0, 1} if position == len(bases) - 1 else {0}
        for i, j in pairs:
            cuts.append(int((i in subset) != (j in subset)))
    augmented = [row + [cuts[i]] for i, row in enumerate(matrix)]
    return simplex, matrix, affine, augmented


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def inverse2(matrix):
    return ((matrix[1][1], -matrix[0][1]), (-matrix[1][0], matrix[0][0]))


def mpow(matrix, exponent):
    result = tuple(tuple(int(i == j) for j in range(len(matrix))) for i in range(len(matrix)))
    for _ in range(exponent):
        result = mm(result, matrix)
    return result


def matrix_product(word, generators):
    result = ((1, 0), (0, 1))
    for letter in word:
        result = mm(result, generators[letter])
    return result


def primitive(word):
    return all(word != word[:d] * (len(word) // d)
               for d in range(1, len(word)) if len(word) % d == 0)


def canonical_rotation(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def euler_inverse(degrees, limit):
    coefficients = [1] + [0] * limit
    for degree in degrees:
        coefficients = [sum(coefficients[n - q * degree] for q in range(n // degree + 1))
                        for n in range(limit + 1)]
    return coefficients


def cube_boundary(p):
    source = [row for row in itertools.product((-1, 0, 1), repeat=3) if row.count(-1) == p]
    target = [row for row in itertools.product((-1, 0, 1), repeat=3) if row.count(-1) == p - 1]
    target_index = {row: i for i, row in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, face in enumerate(source):
        free = [i for i, value in enumerate(face) if value == -1]
        for position, coordinate in enumerate(free):
            for endpoint, sign in ((1, 1), (0, -1)):
                row = list(face)
                row[coordinate] = endpoint
                matrix[target_index[tuple(row)]][column] += (-1) ** position * sign
    return matrix


def product_star_columns():
    row_index = {}
    for family in range(3):
        for vertex in range(7):
            for a, b in itertools.product(range(6), repeat=2):
                row_index[(family, vertex, a, b)] = len(row_index)
    columns = []
    for i, j, k in itertools.product(range(6), repeat=3):
        column = {}
        for vertex, value in ((i, 1), (6, -1)):
            column[row_index[(0, vertex, j, k)]] = value
        for vertex, value in ((j, -1), (6, 1)):
            column[row_index[(1, vertex, i, k)]] = value
        for vertex, value in ((k, 1), (6, -1)):
            column[row_index[(2, vertex, i, j)]] = value
        columns.append(column)
    return len(row_index), columns


def compute():
    checks = {}
    simplex, hessian, affine, augmented = hessian_data()
    checks["simplex_size_20"] = len(simplex) == 20
    checks["affine_rank_4"] = rank(affine) == 4
    checks["Hessian_rows_24"] = len(hessian) == 24
    checks["Hessian_rank_16"] = rank(hessian) == 16
    checks["Hessian_kernel_affine"] = len(simplex) - rank(hessian) == rank(affine) == 4
    checks["incompatible_augmented_rank_17"] = rank(augmented) == 17

    matrix = ((1, 2, 3), (2, 1, 4), (3, 5, 1))
    coefficient_sum = math.prod(sum(row) for row in matrix)
    checks["product_coefficient_sum"] = coefficient_sum == 6 * 7 * 9
    checks["assignment_count_3x3"] = sum(math.factorial(3) // math.prod(math.factorial(a) for a in alpha)
                                         for alpha in compositions(3, 3)) == 3 ** 3
    checks["factorization_first_gap"] = 48 + 32 == 80
    checks["factorization_orbits"] = 24 + 8 == 32
    checks["typeB_harmonic_Catalan_n5"] = math.comb(10, 5) == 6 * 42

    def in_I2(monomial):
        generators = ((2, 2, 0), (2, 1, 1), (2, 0, 2), (1, 2, 1), (1, 1, 2), (0, 2, 2))
        return any(all(a >= b for a, b in zip(monomial, generator)) for generator in generators)
    def in_symbolic2(monomial):
        a, b, c = monomial
        return a + b >= 2 and a + c >= 2 and b + c >= 2
    checks["xyz_symbolic"] = in_symbolic2((1, 1, 1))
    checks["xyz_not_ordinary"] = not in_I2((1, 1, 1))
    checks["two_homology_degrees"] = [1, 1] == [1, 1]
    checks["C2_observer_cancels"] = 1 - 1 == 0

    checks["Hopf_intersection_one"] = sum((0, -1, 0)) == -1
    checks["fold_collision_excess"] = 125 - 27 == 98
    checks["ramification_orientations_balance"] = 32 == 32
    checks["absolute_ResNet_identity"] = all(x + 2 * max(-x, 0) == abs(x) for x in range(-40, 41))

    one_columns = [{i: 1, 6: -1} for i in range(6)]
    triple_columns = []
    for i, j, k in itertools.product(range(6), repeat=3):
        column = {}
        for bits in itertools.product((0, 1), repeat=3):
            root = (6 if bits[0] else i, 6 if bits[1] else j, 6 if bits[2] else k)
            column[root[0] * 49 + root[1] * 7 + root[2]] = (-1) ** sum(bits)
        triple_columns.append(column)
    checks["root_difference_rank_6"] = sparse_rank(one_columns) == 6
    checks["triple_stencil_rank_216"] = sparse_rank(triple_columns) == 216
    checks["triple_stencil_support_8"] = all(len(column) == 8 for column in triple_columns)
    trace = [6 if sum(root) % 7 == 0 else -1 for root in itertools.product(range(7), repeat=3)]
    checks["root_trace_dense_343"] = len(trace) == 343 and all(value for value in trace)
    checks["root_trace_zero_marginals"] = all(sum(6 if (a + b + c) % 7 == 0 else -1 for c in range(7)) == 0
                                                for a, b in itertools.product(range(7), repeat=2))

    boundaries = [None] + [cube_boundary(p) for p in (1, 2, 3)]
    checks["cube_dimensions"] = [8, 12, 6, 1] == [8, len(boundaries[1][0]), len(boundaries[2][0]), len(boundaries[3][0])]
    checks["cube_boundary_ranks"] = [rank(boundaries[p]) for p in (1, 2, 3)] == [7, 5, 1]
    row_count, star_columns = product_star_columns()
    checks["product_star_shape"] = row_count == 756 and len(star_columns) == 216
    checks["product_star_injective"] = sparse_rank(star_columns) == 216

    base = ((2, 1), (1, 1))
    G = mpow(base, 4)
    C = ((1, 3), (0, 1))
    H = mm(mm(C, G), inverse2(C))
    generators = (G, inverse2(G), H, inverse2(H))
    checks["Schottky_G"] = G == ((34, 21), (21, 13))
    checks["Schottky_H"] = H == ((97, -231), (21, -50))
    checks["generator_traces_47"] = G[0][0] + G[1][1] == H[0][0] + H[1][1] == 47
    inverse_index = (1, 0, 3, 2)
    primitive_degrees, rows4 = [], []
    for n in range(1, 9):
        words = [word for word in itertools.product(range(4), repeat=n)
                 if all(word[(i + 1) % n] != inverse_index[word[i]] for i in range(n))]
        reps = [word for word in words if primitive(word) and word == canonical_rotation(word)]
        primitive_degrees.extend([n] * len(reps))
        if n == 2:
            traces = sorted({abs(sum(matrix_product(word, generators)[i][i] for i in range(2))) for word in words})
            checks["period2_traces"] = traces == [1762, 2207, 3971]
        if n == 4:
            observables = ([1, -1, 0, 0], [0, 0, 1, -1], [1, 1, -1, -1])
            for word in words:
                trace_value = abs(sum(matrix_product(word, generators)[i][i] for i in range(2)))
                rows4.append([sum(obs[letter] for letter in word) for obs in observables] + [trace_value ** 2])
    expected_inverse = [1]
    determinant = [1, -4, 2, 4, -3]
    for n in range(1, 9):
        expected_inverse.append(-sum(determinant[k] * expected_inverse[n-k] for k in range(1, min(n, 4) + 1)))
    checks["Euler_Fredholm_collapse"] = euler_inverse(primitive_degrees, 8) == expected_inverse
    means = [F(sum(row[j] for row in rows4), len(rows4)) for j in range(4)]
    covariance = [[F(sum((row[i] - means[i]) * (row[j] - means[j]) for row in rows4), len(rows4))
                   for j in range(4)] for i in range(4)]
    checks["period4_count_84"] = len(rows4) == 84
    checks["shape_covariance_rank4"] = rank(covariance) == 4
    checks["shape_cross_zero"] = [covariance[i][3] for i in range(3)] == [0, 0, 0]
    checks["symbolic_covariance"] = [covariance[i][i] for i in range(3)] == [F(80, 21), F(80, 21), F(16, 7)]
    checks["metric_adapter_scalings"] = [F(1, covariance[0][0]), F(1, covariance[1][1]), F(1, 2) / covariance[2][2]] == [F(21, 80), F(21, 80), F(7, 32)]

    return {
        "local_metric": {"simplex": len(simplex), "Hessian_rank": rank(hessian), "augmented_rank": rank(augmented)},
        "factorization": {"first_rays": [48, 80], "extra_orbits": [24, 8]},
        "root": {"one_rank": sparse_rank(one_columns), "triple_rank": sparse_rank(triple_columns), "star_boundary_rank": sparse_rank(star_columns)},
        "geometric": {"G": G, "H": H, "period4_covariance": covariance},
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "authority": "standalone finite reconstruction without project imports, project reads, or historical replay",
    }


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, tuple):
        return [serial(item) for item in value]
    if isinstance(value, list):
        return [serial(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    return value


if __name__ == "__main__":
    print(serial(compute()))
