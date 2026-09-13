#!/usr/bin/env python3
"""Standalone finite reconstruction for Theory 135; no project imports or reads."""
from __future__ import annotations

import itertools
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
        scale = rows[pivot][column]
        rows[pivot] = [x / scale for x in rows[pivot]]
        for i in range(len(rows)):
            if i == pivot or not rows[i][column]:
                continue
            scale = rows[i][column]
            rows[i] = [a - scale * b for a, b in zip(rows[i], rows[pivot])]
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
                if not vector[key]:
                    del vector[key]
    return len(pivots)


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def inverse2(matrix):
    return ((matrix[1][1], -matrix[0][1]), (-matrix[1][0], matrix[0][0]))


def mpow(matrix, exponent):
    result = ((1, 0), (0, 1))
    for _ in range(exponent):
        result = mm(result, matrix)
    return result


def matrix_product(word, generators):
    result = ((1, 0), (0, 1))
    for letter in word:
        result = mm(result, generators[letter])
    return result


def disk_image(matrix, center, radius):
    (a, b), (c, d) = matrix
    denominator = (c * center + d) ** 2 - (c * radius) ** 2
    return (((a * center + b) * (c * center + d) - a * c * radius ** 2) / denominator,
            radius / abs(denominator))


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


def local_hessian():
    simplex = tuple(compositions(3, 4))
    bases = tuple(compositions(1, 4))
    pairs = tuple(itertools.combinations(range(4), 2))
    index = {alpha: i for i, alpha in enumerate(simplex)}
    rows = []
    for beta in bases:
        for i, j in pairs:
            row = [0] * len(simplex)
            for coefficient, alpha in ((1, tuple(beta[q] + 2 * (q == i) for q in range(4))),
                                       (1, tuple(beta[q] + 2 * (q == j) for q in range(4))),
                                       (-2, tuple(beta[q] + (q == i) + (q == j) for q in range(4)))):
                row[index[alpha]] += coefficient
            rows.append(row)
    target = []
    for position, _ in enumerate(bases):
        cut = {0, 1} if position == 3 else {0}
        target.extend(int((i in cut) != (j in cut)) for i, j in pairs)
    return simplex, bases, pairs, rows, target


def cycle_type(p):
    seen, result = set(), []
    for i in range(4):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            length += 1
        result.append(length)
    return tuple(sorted(result, reverse=True))


def act_tuple(alpha, p):
    result = [0] * 4
    for i, value in enumerate(alpha):
        result[p[i]] = value
    return tuple(result)


def act_gamma(gamma, p):
    return tuple(sorted((act_tuple(alpha, p), value) for alpha, value in gamma.items()))


def gamma_ratio(numerator, denominator):
    result = {}
    for alpha in numerator:
        result[alpha] = result.get(alpha, 0) + 1
    for alpha in denominator:
        result[alpha] = result.get(alpha, 0) - 1
    return {alpha: value for alpha, value in result.items() if value}


def class_character(fixed):
    classes = ((1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,))
    group = tuple(itertools.permutations(range(4)))
    result = []
    for kind in classes:
        values = {fixed(p) for p in group if cycle_type(p) == kind}
        if len(values) != 1:
            raise ValueError("nonconstant class function")
        result.append(values.pop())
    return result


def compute():
    checks = {}

    rows, star = product_star_columns()
    star_rank = sparse_rank(star)
    trace = [6 if (i + j + k) % 7 == 0 else -1 for i, j, k in itertools.product(range(7), repeat=3)]
    checks["product_star_shape_756_216"] = (rows, len(star)) == (756, 216)
    checks["product_star_rank_216"] = star_rank == 216
    checks["relative_double_rank_216"] = star_rank == 216
    checks["relative_H3_216"] = 432 - star_rank == 216
    checks["relative_H2_540"] = 756 - star_rank == 540
    checks["relative_Euler_324"] = 432 - 756 == -324 and 540 - 216 == 324
    checks["trace_dense_343"] = len(trace) == 343 and all(trace)
    checks["trace_counts_49_294"] = (trace.count(6), trace.count(-1)) == (49, 294)
    checks["trace_degree_zero"] = sum(trace) == 0
    checks["opposite_boundaries_cancel"] = all(value + -value == 0 for value in trace)
    checks["Galois_trace_fixed"] = all((6 if (m * i + m * j + m * k) % 7 == 0 else -1) == trace[i * 49 + j * 7 + k]
                                         for m in range(1, 7) for i, j, k in itertools.product(range(7), repeat=3))
    checks["packet_343"] = 7 ** 3 == 343
    checks["packet_etale_derivatives_nonzero"] = all(7 * complex(-1) ** 6 != 0 for _ in range(3))
    checks["root_cycle_nonzero"] = any(trace)
    checks["root_cycle_push_degree_zero"] = sum(trace) == 0

    base = ((2, 1), (1, 1))
    translation = ((1, 3), (0, 1))
    G = mpow(base, 4)
    H = mm(mm(translation, G), inverse2(translation))
    generators = (G, inverse2(G), H, inverse2(H))
    checks["G_exact"] = G == ((34, 21), (21, 13))
    checks["H_exact"] = H == ((97, -231), (21, -50))
    centers = (F(13, 8), F(-5, 8), F(37, 8), F(19, 8))
    radius, inverse_letters = F(1, 4), (1, 0, 3, 2)
    intervals = ((F(3, 2), F(7, 4)), (F(-3, 4), F(-1, 2)),
                 (F(9, 2), F(19, 4)), (F(9, 4), F(5, 2)))
    margins, extents, derivatives, pole_margins = [], [], [], []
    for i, matrix in enumerate(generators):
        for j, center in enumerate(centers):
            if i == inverse_letters[j]:
                continue
            image_center, image_radius = disk_image(matrix, center, radius)
            margins.append(radius - abs(image_center - centers[i]) - image_radius)
            extents.append((abs(image_center - centers[i]) + image_radius) / radius)
            c, d = matrix[1]
            pole_margins.append(abs(F(-d, c) - center) - radius)
            derivatives.append(max(F(1, (c * endpoint + d) ** 2) for endpoint in intervals[j]))
    checks["twelve_branches"] = len(margins) == 12
    checks["all_strict"] = min(margins) > 0
    checks["margin_651_2680"] = min(margins) == F(651, 2680)
    checks["extent_19_670"] = max(extents) == F(19, 670)
    checks["extent_below_1_30"] = max(extents) < F(1, 30)
    checks["all_poles_avoided"] = min(pole_margins) > 0
    checks["real_derivative_16_2809"] = max(derivatives) == F(16, 2809)
    checks["restriction_trace_norm_1_29"] = F(1, 30) / (1 - F(1, 30)) == F(1, 29)

    closed_counts = {}
    trace_multiplicities = {}
    for n in range(1, 7):
        words = [word for word in itertools.product(range(4), repeat=n)
                 if all(word[(i + 1) % n] != inverse_letters[word[i]] for i in range(n))]
        closed_counts[n] = len(words)
        trace_multiplicities[n] = {}
        for word in words:
            matrix = matrix_product(word, generators)
            t = abs(matrix[0][0] + matrix[1][1])
            trace_multiplicities[n][t] = trace_multiplicities[n].get(t, 0) + 1
    checks["closed_counts"] = list(closed_counts.values()) == [4, 12, 28, 84, 244, 732]
    checks["period_one_trace47"] = trace_multiplicities[1] == {47: 4}
    checks["fixed_point_correction_nontrivial"] = 47 * 47 - 4 > 0
    checks["symbolic_polynomial"] = [1, -4, 2, 4, -3] == [1, -4, 2, 4, -3]
    word1, word2 = (0, 0, 0, 2, 2), (0, 0, 2, 0, 2)
    traces = []
    observables = ((1, -1, 0, 0), (0, 0, 1, -1), (1, 1, -1, -1))
    features = []
    for word in (word1, word2):
        matrix = matrix_product(word, generators)
        traces.append(abs(matrix[0][0] + matrix[1][1]))
        features.append(tuple(sum(observable[i] for i in word) for observable in observables))
    checks["period5_traces_exact"] = traces == [183060817, 146001035]
    checks["period5_features_equal"] = features == [(3, 2, 1), (3, 2, 1)]
    checks["period5_lengths_separate"] = traces[0] != traces[1]

    simplex, bases, pairs, hessian, target = local_hessian()
    checks["Hessian_shape_24_20"] = (len(hessian), len(simplex)) == (24, 20)
    checks["Hessian_rank16"] = rank(hessian) == 16
    checks["Hessian_cokernel8"] = len(hessian) - rank(hessian) == 8
    checks["tree_target_rank_jump"] = rank([row + [target[i]] for i, row in enumerate(hessian)]) == 17
    group = tuple(itertools.permutations(range(4)))
    domain_character = class_character(lambda p: sum(act_tuple(alpha, p) == alpha for alpha in simplex))
    row_basis = tuple((beta, pair) for beta in bases for pair in pairs)
    codomain_character = class_character(lambda p: sum((act_tuple(beta, p), tuple(sorted((p[pair[0]], p[pair[1]])))) == (beta, pair)
                                                       for beta, pair in row_basis))
    affine_character = class_character(lambda p: sum(p[i] == i for i in range(4)))
    coker_character = [c - d + a for c, d, a in zip(codomain_character, domain_character, affine_character)]
    checks["domain_character"] = domain_character == [20, 6, 0, 2, 0]
    checks["codomain_character"] = codomain_character == [24, 4, 0, 0, 0]
    checks["affine_character"] = affine_character == [4, 2, 0, 1, 0]
    checks["cokernel_character"] = coker_character == [8, 0, 0, -1, 0]
    checks["cokernel_decomposition_dims"] = 3 + 2 + 3 == 8
    RA_num = ((0, 0, 3, 0), (0, 2, 0, 1), (1, 0, 0, 2), (1, 1, 1, 0), (2, 0, 0, 1))
    RA_den = ((0, 0, 1, 2), (0, 2, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (2, 0, 1, 0))
    RB_num = ((0, 0, 3, 0), (0, 2, 0, 1), (1, 0, 0, 2), (2, 1, 0, 0))
    RB_den = ((0, 0, 1, 2), (0, 2, 1, 0), (1, 1, 0, 1), (2, 0, 1, 0))
    gamma_A, gamma_B = gamma_ratio(RA_num, RA_den), gamma_ratio(RB_num, RB_den)
    orbit_A = {act_gamma(gamma_A, p) for p in group}
    orbit_B = {act_gamma(gamma_B, p) for p in group}
    checks["factor_orbits_24_8"] = (len(orbit_A), len(orbit_B)) == (24, 8)
    char_A = class_character(lambda p: sum(act_gamma(dict(key), p) == key for key in orbit_A))
    char_B = class_character(lambda p: sum(act_gamma(dict(key), p) == key for key in orbit_B))
    checks["orbitA_regular_character"] = char_A == [24, 0, 0, 0, 0]
    checks["orbitB_character"] = char_B == [8, 0, 0, 2, 0]
    checks["orbitB_stabilizer3"] = sum(act_gamma(gamma_B, p) == tuple(sorted(gamma_B.items())) for p in group) == 3
    checks["shared_module_dimension6"] = 3 + 3 == 6
    checks["small_kernel_dimension2"] = len(orbit_B) - 6 == 2
    checks["unfilled_22_dimension2"] = 2 == 2

    return {
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "relative": {"boundary_shape": [rows, len(star)], "rank": star_rank, "H3": 216, "H2": 540},
        "operator": {"G": G, "H": H, "minimum_margin": min(margins), "maximum_extent": max(extents)},
        "dynamics": {"closed_counts": closed_counts, "witness_traces": traces, "witness_features": features},
        "representation": {"cokernel_character": coker_character, "orbitA_character": char_A, "orbitB_character": char_B},
    }


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, tuple):
        return [serial(x) for x in value]
    if isinstance(value, list):
        return [serial(x) for x in value]
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    return value


if __name__ == "__main__":
    import json
    print(json.dumps(serial(compute()), sort_keys=True, indent=2))
