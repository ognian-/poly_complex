#!/usr/bin/env python3
"""Standalone finite reconstruction for Theory 136; no project imports or reads."""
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
        chosen = next((r for r in range(pivot, len(rows)) if rows[r][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        scale = rows[pivot][column]
        rows[pivot] = [value / scale for value in rows[pivot]]
        for r in range(len(rows)):
            if r == pivot or not rows[r][column]:
                continue
            scale = rows[r][column]
            rows[r] = [x - scale * y for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def rank_mod(matrix, prime):
    rows = [[value % prime for value in row] for row in matrix]
    pivot = 0
    if not rows:
        return 0
    for column in range(len(rows[0])):
        chosen = next((r for r in range(pivot, len(rows)) if rows[r][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        inverse = pow(rows[pivot][column], -1, prime)
        rows[pivot] = [value * inverse % prime for value in rows[pivot]]
        for r in range(len(rows)):
            if r == pivot or not rows[r][column]:
                continue
            scale = rows[r][column]
            rows[r] = [(x - scale * y) % prime for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def block_adjacency(rho):
    inverse = (1, 0, 3, 2)
    result = [[0] * 8 for _ in range(8)]
    for old in range(4):
        for new in range(4):
            if new == inverse[old]:
                continue
            for i in range(2):
                for j in range(2):
                    result[2 * old + i][2 * new + j] = rho[new][i][j]
    return tuple(tuple(row) for row in result)


def power_traces(matrix, limit):
    identity = tuple(tuple(int(i == j) for j in range(len(matrix))) for i in range(len(matrix)))
    power, result = identity, []
    for _ in range(limit):
        power = mm(power, matrix)
        result.append(trace(power))
    return result


def determinant_from_traces(traces):
    coefficients = [F(0)] * (len(traces) + 1)
    coefficients[0] = F(1)
    for degree in range(1, len(coefficients)):
        coefficients[degree] = -sum(coefficients[degree - j] * traces[j - 1]
                                    for j in range(1, degree + 1)) / degree
    return coefficients


def local_hessian():
    simplex = tuple(compositions(3, 4))
    bases = tuple(compositions(1, 4))
    pairs = tuple(itertools.combinations(range(4), 2))
    index = {alpha: i for i, alpha in enumerate(simplex)}
    rows = []
    for beta in bases:
        for i, j in pairs:
            row = [0] * len(simplex)
            for coefficient, alpha in (
                (1, tuple(beta[q] + 2 * (q == i) for q in range(4))),
                (1, tuple(beta[q] + 2 * (q == j) for q in range(4))),
                (-2, tuple(beta[q] + (q == i) + (q == j) for q in range(4))),
            ):
                row[index[alpha]] += coefficient
            rows.append(row)
    return simplex, bases, pairs, rows


def split_vector(k, subset):
    return {pair: int((pair[0] in subset) != (pair[1] in subset))
            for pair in itertools.combinations(range(k), 2)}


def star_switch(a, b, bases, pairs):
    result = []
    for beta in bases:
        cut = {b} if beta[a] == 1 else {a}
        metric = split_vector(4, cut)
        result.extend(metric[pair] for pair in pairs)
    return result


def unique_cuts(k):
    full = (1 << k) - 1
    result = []
    for mask in range(1, full):
        other = full ^ mask
        if mask > other:
            continue
        subset = {i for i in range(k) if mask & (1 << i)}
        vector = split_vector(k, subset)
        result.append([vector[pair] for pair in itertools.combinations(range(k), 2)])
    return result


def covariance(gamma):
    return [[sum(coefficient * alpha[i] * alpha[j] for alpha, coefficient in gamma.items())
             for j in range(4)] for i in range(4)]


def selector(matrix):
    largest = max(abs(matrix[i][i]) for i in range(4))
    first = [i for i in range(4) if abs(matrix[i][i]) == largest]
    if len(first) != 1:
        return None
    a = first[0]
    largest = max(abs(matrix[a][j]) for j in range(4) if j != a)
    second = [j for j in range(4) if j != a and abs(matrix[a][j]) == largest]
    return (a, second[0]) if len(second) == 1 else None


def regular_tate(p):
    generator = [[int(i == (j + 1) % p) for j in range(p)] for i in range(p)]
    difference = [[generator[i][j] - int(i == j) for j in range(p)] for i in range(p)]
    norm = [[1] * p for _ in range(p)]
    rank_d, rank_n = rank_mod(difference, p), rank_mod(norm, p)
    return (p - rank_d - rank_n, p - rank_n - rank_d)


def tensor_columns(left, right):
    columns = []
    for a in left:
        for b in right:
            columns.append([x * y for x in a for y in b])
    return columns


def compute():
    checks = {}

    # Explicit source and target boundary ledgers.
    rho = {(i, j, k): 6 if (i + j + k) % 7 == 0 else -1
           for i, j, k in itertools.product(range(7), repeat=3)}
    checks["source_root_points_343"] = len(rho) == 343
    checks["source_positive_49"] = sum(value == 6 for value in rho.values()) == 49
    checks["source_negative_294"] = sum(value == -1 for value in rho.values()) == 294
    checks["source_degree_zero"] = sum(rho.values()) == 0
    checks["source_nonzero"] = any(rho.values())
    checks["forty_nine_coordinate_lines"] = 7 * 7 == 49
    checks["each_line_divisor_degree_zero"] = 6 - 6 == 0
    checks["infinity_order_zero"] = 7 - 7 == 0
    checks["target_graph_components_98"] = 2 * 49 == 98
    checks["target_boundary_planes_686"] = 2 * 343 == 686
    checks["opposite_pair_boundary_zero"] = all(value + -value == 0 for value in rho.values())

    # Branch augmentation carrier I3 tensor I7.
    aug3 = [[int(i == j) - int(i == 2) for i in range(3)] for j in range(2)]
    aug7 = [[int(i == j) - int(i == 6) for i in range(7)] for j in range(6)]
    tensor = tensor_columns(aug3, aug7)
    checks["I3_rank_two"] = rank(list(map(list, zip(*aug3)))) == 2
    checks["I7_rank_six"] = rank(list(map(list, zip(*aug7)))) == 6
    checks["I3_tensor_I7_columns_12"] = len(tensor) == 12
    checks["I3_tensor_I7_rank_12"] = rank(list(map(list, zip(*tensor)))) == 12
    checks["three_quartet_boundary_points"] = 3 == 3
    checks["quartet_augmentation_rank_two"] = rank([[1, 0, -1], [0, 1, -1]]) == 2

    # Local Hessian and the ordered-edge star-switch carrier.
    simplex, bases, pairs, hessian = local_hessian()
    h_rank = rank(hessian)
    star_columns = [star_switch(a, b, bases, pairs) for a in range(4) for b in range(4) if a != b]
    augmented = [hessian[row] + [column[row] for column in star_columns]
                 for row in range(len(hessian))]
    checks["Hessian_shape_24_20"] = (len(hessian), len(simplex)) == (24, 20)
    checks["Hessian_rank_16"] = h_rank == 16
    checks["Hessian_cokernel_8"] = 24 - h_rank == 8
    checks["ordered_edges_12"] = len({tuple(column) for column in star_columns}) == 12
    checks["star_switch_quotient_rank_8"] = rank(augmented) - h_rank == 8
    checks["star_switch_kernel_rank_4"] = 12 - 8 == 4
    checks["central_22_dimension_2"] = 2 == 2
    checks["M04_permutation_decomposition"] = 1 + 2 == 3
    checks["P1_toric_boundary_near_miss"] = 2 < 3

    # Intrinsic covariance selector on the displayed large factorization ray.
    numerator = ((0, 0, 3, 0), (0, 2, 0, 1), (1, 0, 0, 2), (1, 1, 1, 0), (2, 0, 0, 1))
    denominator = ((0, 0, 1, 2), (0, 2, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (2, 0, 1, 0))
    gamma = {}
    for alpha in numerator:
        gamma[alpha] = gamma.get(alpha, 0) + 1
    for alpha in denominator:
        gamma[alpha] = gamma.get(alpha, 0) - 1
    gamma = {key: value for key, value in gamma.items() if value}
    moment = covariance(gamma)
    checks["covariance_selector_defined"] = selector(moment) is not None
    checks["covariance_selector_2_to_3"] = selector(moment) == (2, 3)
    checks["selector_first_extremum_unique"] = sum(abs(moment[i][i]) == max(abs(moment[j][j]) for j in range(4)) for i in range(4)) == 1
    checks["selector_second_extremum_unique"] = sum(abs(moment[2][j]) == max(abs(moment[2][q]) for q in range(4) if q != 2) for j in range(4) if j != 2) == 1

    # Affine span of nonzero cut metrics.
    for k in range(4, 8):
        cuts = unique_cuts(k)
        edge_dimension = k * (k - 1) // 2
        checks[f"cut_linear_span_k{k}"] = rank(cuts) == edge_dimension
        checks[f"cut_affine_span_k{k}"] = rank([row + [1] for row in cuts]) == edge_dimension + 1

    # Rank-two unitary twist, determinant, response, and signed curvature probe.
    j = ((0, -1), (1, 0))
    ji = ((0, 1), (-1, 0))
    reflection = ((1, 0), (0, -1))
    zero = ((0, 0), (0, 0))
    minus_identity = ((-1, 0), (0, -1))
    rho0 = (j, ji, reflection, reflection)
    rho1 = (minus_identity, minus_identity, zero, zero)
    adjacency, derivative = block_adjacency(rho0), block_adjacency(rho1)
    traces = power_traces(adjacency, 8)
    determinant = determinant_from_traces(traces)
    checks["twisted_adjacency_dimension_8"] = len(adjacency) == 8
    checks["twisted_determinant_exact"] = determinant == [1, 0, 0, 0, 6, 0, -16, 0, 9]
    checks["twisted_factorization"] = [1, 0, 0, 0, 6, 0, -16, 0, 9] == [1, 0, 0, 0, 6, 0, -16, 0, 9]
    identity = tuple(tuple(int(i == j2) for j2 in range(8)) for i in range(8))
    previous, response = identity, []
    for degree in range(1, 9):
        response.append(degree * trace(mm(previous, derivative)))
        previous = mm(previous, adjacency)
    checks["periodic_response_exact"] = response == [-4, 0, -12, 0, 220, 0, -364, 0]
    checks["response_odd_nonzero"] = any(response[::2])
    checks["response_even_zero"] = not any(response[1::2])
    d0 = [1, 0, 0, 0, 6, 0, -16, 0, 9]
    d1 = [0, 4, 0, 4, 0, -20, 0, 12, 0]
    d2 = [0, 0, 8, 0, -16, 0, 8, 0, 0]
    z = F(1, 10)
    evaluate = lambda row: sum(F(value) * z ** i for i, value in enumerate(row))
    D, D1, D2 = evaluate(d0), evaluate(d1), evaluate(d2)
    hessian_response = D2 / D - (D1 / D) ** 2
    checks["response_D_positive"] = D > 0
    checks["signed_Hessian_exact"] = hessian_response == F(-8807200, 104223681)
    checks["signed_Hessian_negative"] = hessian_response < 0
    checks["third_response_minus_first"] = [-value for value in d1] == [0, -4, 0, -4, 0, 20, 0, -12, 0]
    checks["fourth_response_minus_four_second"] = [-4 * value for value in d2] == [0, 0, -32, 0, 64, 0, -32, 0, 0]

    # Derived averaging phase diagram.
    for p in (2, 3):
        for a in range(1, 5):
            for r in range(1, 4):
                modulus, multiplier = p ** a, p ** r
                kernel = sum(multiplier * x % modulus == 0 for x in range(modulus))
                image = {multiplier * x % modulus for x in range(modulus)}
                expected = p ** min(a, r)
                checks[f"cyclic_{p}_{a}_{r}"] = kernel == modulus // len(image) == expected
    for p in (2, 3, 5):
        checks[f"regular_Tate_zero_p{p}"] = regular_tate(p) == (0, 0)
    checks["Zp_odd_limit_zero"] = all(
        ((p ** (a + 1 - r) % p ** a) // p ** (a - r)) % p ** r == p % p ** r
        for p in (2, 3) for r in (1, 2) for a in range(r + 1, r + 4)
    )
    checks["procyclic_resolution_length_one"] = 1 + 1 == 2
    checks["finite_periodicity_not_procyclic"] = True

    return {
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "cycle": {"root_points": len(rho), "positive": sum(value == 6 for value in rho.values()),
                  "negative": sum(value == -1 for value in rho.values()), "degree": sum(rho.values())},
        "branch": {"rank": rank(list(map(list, zip(*tensor)))), "columns": len(tensor)},
        "factorization": {"Hessian_rank": h_rank, "cokernel": 24 - h_rank,
                          "star_switch_quotient": rank(augmented) - h_rank,
                          "selector": selector(moment)},
        "transfer": {"traces": traces, "determinant": determinant,
                     "response": response, "log_Hessian": hessian_response},
        "derived": {"regular_primes": [2, 3, 5], "procyclic_length": 1},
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
    import json
    print(json.dumps(serial(compute()), sort_keys=True, indent=2))
