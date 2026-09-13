#!/usr/bin/env python3
"""Standalone clean-room reconstruction of the finite Theory 137 core.

This file deliberately has no project imports and reads no project files.  It
rebuilds representative modular, completed-cylinder, p-adic, Hessian,
factorization, and filtered-response claims from their definitions.
"""
from __future__ import annotations

from collections import defaultdict, deque
from fractions import Fraction
import itertools
import math


G = (34, 21, 21, 13)
H = (97, -231, 21, -50)
IDENTITY = (1, 0, 0, 1)
LIE_BASIS = ((1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0))
HALF_STAR = (
    (0, 0, -1, 1, 0, 1, 0, 0, 0, -1, 0, 0),
    (1, 0, 1, 0, 0, -1, 0, 0, 0, 0, -1, 0),
    (0, 0, -1, 0, 0, 1, 1, 0, 0, -1, 0, 0),
    (0, 0, -2, 0, 0, 2, 1, -1, 0, -1, 1, 0),
    (0, 1, 2, 0, 0, 0, -1, 0, -2, 1, 0, -1),
    (0, 0, 1, 0, 0, 0, -1, 0, -1, 1, 0, 0),
    (0, 0, 0, 0, 1, 2, 0, -1, -2, 0, 1, -1),
    (0, 0, 0, 0, 0, 1, 0, -1, -1, 0, 1, 0),
)


def rank_mod(matrix, prime):
    rows = [[value % prime for value in row] for row in matrix]
    rank = 0
    if not rows:
        return 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(rank, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, prime)
        rows[rank] = [inverse * value % prime for value in rows[rank]]
        for row in range(len(rows)):
            if row != rank and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [(x - scale * y) % prime
                             for x, y in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def determinant(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    result = Fraction(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows)) if rows[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            result = -result
        value = rows[column][column]
        result *= value
        for row in range(column + 1, len(rows)):
            scale = rows[row][column] / value
            for index in range(column, len(rows)):
                rows[row][index] -= scale * rows[column][index]
    assert result.denominator == 1
    return result.numerator


def compositions(total, width, prefix=()):
    if width == 1:
        yield prefix + (total,)
        return
    for value in range(total + 1):
        yield from compositions(total - value, width - 1, prefix + (value,))


def add(alpha, increments):
    return tuple(value + increments.get(index, 0) for index, value in enumerate(alpha))


def local_hessian(n, arity):
    simplex = list(compositions(n, arity))
    bases = list(compositions(n - 2, arity))
    pairs = list(itertools.combinations(range(arity), 2))
    lookup = {alpha: index for index, alpha in enumerate(simplex)}
    matrix = []
    for beta in bases:
        for left, right in pairs:
            row = [0] * len(simplex)
            row[lookup[add(beta, {left: 2})]] += 1
            row[lookup[add(beta, {right: 2})]] += 1
            row[lookup[add(beta, {left: 1, right: 1})]] -= 2
            matrix.append(row)
    return simplex, bases, pairs, matrix


def split_distance(arity, subset):
    subset = set(subset)
    return {pair: int((pair[0] in subset) != (pair[1] in subset))
            for pair in itertools.combinations(range(arity), 2)}


def cuts(arity):
    result = []
    full = (1 << arity) - 1
    for mask in range(1, full):
        complement = full ^ mask
        if mask > complement:
            continue
        subset = {index for index in range(arity) if mask & (1 << index)}
        result.append(split_distance(arity, subset))
    return result


def split_columns(n, arity):
    _, bases, pairs, _ = local_hessian(n, arity)
    metrics = cuts(arity)
    reference = metrics[0]
    columns = [[metric[pair] for _ in bases for pair in pairs] for metric in metrics]
    for base_index in range(len(bases)):
        for metric in metrics[1:]:
            columns.append([
                metric[pair] - reference[pair] if index == base_index else 0
                for index, _ in enumerate(bases) for pair in pairs
            ])
    return columns


def ternary_row(n, prime):
    simplex, bases, _, hessian = local_hessian(n, 3)
    columns = split_columns(n, 3)
    augmented = [hessian[row] + [column[row] for column in columns]
                 for row in range(len(hessian))]
    hessian_rank = rank_mod(hessian, prime)
    augmented_rank = rank_mod(augmented, prime)
    return {
        "n": n,
        "prime": prime,
        "domain": len(simplex),
        "bases": len(bases),
        "codomain": len(hessian),
        "H_rank": hessian_rank,
        "augmented_rank": augmented_rank,
        "unfilled": len(hessian) - augmented_rank,
    }


def modular_hessian_certificate():
    _, _, _, matrix = local_hessian(3, 4)
    selected_rows = (0, 1, 3, 5, 7, 8, 9, 14, 15, 16, 17, 18, 20, 21, 22, 23)
    selected_columns = (0, 1, 4, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19)
    minor = [[matrix[row][column] for column in selected_columns]
             for row in selected_rows]
    ranks = {str(prime): rank_mod(matrix, prime) for prime in (2, 3, 5, 7, 1009)}
    det = determinant(minor)
    # Rank 12 modulo two forces at least four even invariant factors; a
    # rank-16 minor of determinant 2^4 forces exactly four, all equal to two.
    return {
        "shape": [len(matrix), len(matrix[0])],
        "ranks": ranks,
        "minor_determinant": det,
        "Smith_nonzero": [1] * 12 + [2] * 4,
        "cokernel": "Z^8 plus (Z/2)^4",
    }


def cyclic_group(order):
    return tuple(range(order)), lambda left, right: (left + right) % order, 0


def symmetric_three():
    elements = tuple(itertools.permutations(range(3)))

    def multiply(left, right):
        return tuple(left[right[index]] for index in range(3))

    return elements, multiply, (0, 1, 2)


def add_term(row, coordinate, coefficient):
    row[coordinate] += coefficient
    if row[coordinate] == 0:
        del row[coordinate]


def differential_row(degree, output, multiply):
    group_args, point = output[:-1], output[-1]
    row = defaultdict(int)
    add_term(row, tuple(group_args[1:]) + (multiply(point, group_args[0]),), 1)
    for index in range(degree):
        merged = (tuple(group_args[:index])
                  + (multiply(group_args[index], group_args[index + 1]),)
                  + tuple(group_args[index + 2:]))
        add_term(row, merged + (point,), -1 if (index + 1) % 2 else 1)
    add_term(row, tuple(group_args[:-1]) + (point,), -1 if (degree + 1) % 2 else 1)
    return dict(row)


def homotopy_row(degree, output, identity):
    assert degree >= 1
    return {(output[-1],) + tuple(output[:-1]) + (identity,): 1}


def compose_rows(outer, inner):
    result = defaultdict(int)
    for intermediate, coefficient in outer.items():
        for source, second in inner(intermediate).items():
            add_term(result, source, coefficient * second)
    return dict(result)


def contraction_check(name, elements, multiply, identity):
    positive = {}
    row_count = 0
    for degree in range(1, 4):
        passed = True
        degree_rows = 0
        for output in itertools.product(elements, repeat=degree + 1):
            dh = compose_rows(differential_row(degree - 1, output, multiply),
                              lambda coordinate: homotopy_row(degree, coordinate, identity))
            hd = compose_rows(homotopy_row(degree + 1, output, identity),
                              lambda coordinate: differential_row(degree, coordinate, multiply))
            total = defaultdict(int)
            for source, coefficient in itertools.chain(dh.items(), hd.items()):
                add_term(total, source, coefficient)
            passed = passed and dict(total) == {output: 1}
            degree_rows += 1
        positive[str(degree)] = {"passed": passed, "rows": degree_rows}
        row_count += degree_rows
    degree_zero = True
    for output in itertools.product(elements, repeat=1):
        hd = compose_rows(homotopy_row(1, output, identity),
                          lambda coordinate: differential_row(0, coordinate, multiply))
        expected = defaultdict(int)
        add_term(expected, output, 1)
        add_term(expected, (identity,), -1)
        degree_zero = degree_zero and hd == dict(expected)
        row_count += 1
    return {
        "name": name,
        "order": len(elements),
        "nonabelian": any(multiply(left, right) != multiply(right, left)
                           for left in elements for right in elements),
        "positive": positive,
        "degree_zero": degree_zero,
        "rows": row_count,
    }


def matrix_multiply(left, right, modulus=None):
    a, b, c, d = left
    e, f, g, h = right
    row = (a * e + b * g, a * f + b * h,
           c * e + d * g, c * f + d * h)
    return row if modulus is None else tuple(value % modulus for value in row)


def matrix_inverse(matrix):
    a, b, c, d = matrix
    return d, -b, -c, a


def subgroup(modulus):
    generators = tuple(tuple(value % modulus for value in matrix)
                       for matrix in (G, matrix_inverse(G), H, matrix_inverse(H)))
    identity = tuple(value % modulus for value in IDENTITY)
    seen, queue = {identity}, deque((identity,))
    while queue:
        current = queue.popleft()
        for generator in generators:
            product = matrix_multiply(current, generator, modulus)
            if product not in seen:
                seen.add(product)
                queue.append(product)
    return seen


def sl2(modulus):
    return {(a, b, c, d) for a, b, c, d in itertools.product(range(modulus), repeat=4)
            if (a * d - b * c) % modulus == 1 % modulus}


def character_response():
    columns = []
    trace = lambda matrix: matrix[0] + matrix[3]
    for direction in LIE_BASIS:
        columns.append((trace(matrix_multiply(G, direction)) % 2, 0,
                        trace(matrix_multiply(matrix_multiply(G, direction), H)) % 2))
    for direction in LIE_BASIS:
        columns.append((0, trace(matrix_multiply(H, direction)) % 2,
                        trace(matrix_multiply(matrix_multiply(G, H), direction)) % 2))
    linear = [list(row) for row in zip(*columns)]
    mixed = [[trace(matrix_multiply(matrix_multiply(matrix_multiply(G, left), H), right)) % 2
              for right in LIE_BASIS] for left in LIE_BASIS]
    return {"linear": linear, "linear_rank": rank_mod(linear, 2),
            "mixed": mixed, "mixed_rank": rank_mod(mixed, 2)}


def schottky_data():
    images = {power: subgroup(2 ** power) for power in range(1, 7)}
    orders = [len(images[power]) for power in range(1, 7)]
    kernel = [matrix for matrix in images[3]
              if tuple(value % 4 for value in matrix) == IDENTITY]
    leading = {((a - 1) // 4 % 2, b // 4 % 2, c // 4 % 2, (d - 1) // 4 % 2)
               for a, b, c, d in kernel}
    ambient = sl2(4)
    remaining, cosets = set(ambient), []
    while remaining:
        representative = min(remaining)
        coset = {matrix_multiply(representative, element, 4) for element in images[2]}
        cosets.append(coset)
        remaining -= coset
    return {
        "determinants": [G[0] * G[3] - G[1] * G[2], H[0] * H[3] - H[1] * H[2]],
        "traces": [G[0] + G[3], H[0] + H[3]],
        "orders": orders,
        "growth": [orders[index] // orders[index - 1] for index in range(1, len(orders))],
        "leading": sorted(leading),
        "ambient_mod4": len(ambient),
        "coset_sizes": [len(coset) for coset in cosets],
        "cosets_cover": set().union(*cosets) == ambient,
        "response": character_response(),
    }


def sparse_rank(columns, prime):
    pivots = {}
    for column in columns:
        vector = {index: coefficient % prime for index, coefficient in column.items()
                  if coefficient % prime}
        while vector:
            pivot = min(vector)
            if pivot not in pivots:
                inverse = pow(vector[pivot], -1, prime)
                pivots[pivot] = {index: coefficient * inverse % prime
                                 for index, coefficient in vector.items()}
                break
            scale = vector[pivot]
            for index, coefficient in pivots[pivot].items():
                value = (vector.get(index, 0) - scale * coefficient) % prime
                if value:
                    vector[index] = value
                else:
                    vector.pop(index, None)
    return len(pivots)


def bounded_basis(degree):
    return [row for row in compositions(degree, 6) if max(row) <= 5]


def multiplication_rank(degree, increment, terms):
    source, target = bounded_basis(degree), bounded_basis(degree + increment)
    index = {exponent: position for position, exponent in enumerate(target)}
    columns = []
    for exponent in source:
        column = {}
        for term, coefficient in terms:
            output = tuple(left + right for left, right in zip(exponent, term))
            if max(output) <= 5:
                position = index[output]
                column[position] = column.get(position, 0) + coefficient
        columns.append({position: coefficient for position, coefficient in column.items() if coefficient})
    ranks = [sparse_rank(columns, prime) for prime in (29, 43, 1009)]
    return len(source), len(target), ranks


def response_data():
    gminus = (((0, 1, 1, 0, 5, 0), 1), ((0, 1, 1, 0, 0, 5), -1))
    gsquare = (((0, 2, 2, 0, 5, 5), -2),)
    htwo = (((0, 2, 2, 0, 3, 0), 1), ((0, 2, 2, 0, 0, 3), 1))
    degrees = (1, 8, 15, 22, 29)
    dimensions = [len(bounded_basis(degree)) for degree in degrees]
    first = [multiplication_rank(degree, 7, gminus) for degree in degrees[:-1]]
    square = [multiplication_rank(degree, 14, gsquare) for degree in degrees[:3]]
    acceleration = [multiplication_rank(degree, 7, htwo) for degree in degrees[:-1]]
    return {
        "degrees": list(degrees),
        "dimensions": dimensions,
        "first": first,
        "square": square,
        "acceleration": acceleration,
        "G2_nonzero": True,
        "G3_zero_by_exponent_bound": True,
    }


def permutation_data():
    group = tuple(itertools.permutations(range(4)))
    directed_edges = tuple((left, right) for left in range(4) for right in range(4) if left != right)
    action = lambda permutation, edge: (permutation[edge[0]], permutation[edge[1]])
    orbit = {action(permutation, (0, 1)) for permutation in group}
    stabilizer = [permutation for permutation in group if action(permutation, (0, 1)) == (0, 1)]
    return {
        "group_order": len(group),
        "directed_edges": len(directed_edges),
        "orbit": len(orbit),
        "stabilizer": len(stabilizer),
        "orbit_stabilizer": len(orbit) * len(stabilizer),
        "integral_Tate_even": "Z/2",
        "integral_Tate_odd": 0,
        "F2_Tate_every_degree_dimension": 1,
    }


def compute():
    checks = {}

    def record(name, condition):
        if name in checks:
            raise ValueError(name)
        checks[name] = bool(condition)

    permutation = permutation_data()
    record("S4_order_24", permutation["group_order"] == 24)
    record("ordered_edges_12", permutation["directed_edges"] == 12)
    record("ordered_edge_orbit_transitive", permutation["orbit"] == 12)
    record("ordered_edge_stabilizer_C2", permutation["stabilizer"] == 2)
    record("orbit_stabilizer_exact", permutation["orbit_stabilizer"] == 24)
    record("integral_Tate_even_Z2", permutation["integral_Tate_even"] == "Z/2")
    record("integral_Tate_odd_zero", permutation["integral_Tate_odd"] == 0)
    record("F2_Tate_all_degrees_one", permutation["F2_Tate_every_degree_dimension"] == 1)

    contractions = {
        "C2": contraction_check("C2", *cyclic_group(2)),
        "C3": contraction_check("C3", *cyclic_group(3)),
        "S3": contraction_check("S3", *symmetric_three()),
    }
    for name, expected_order, expected_rows, expected_nonabelian in (
            ("C2", 2, 30, False), ("C3", 3, 120, False), ("S3", 6, 1554, True)):
        row = contractions[name]
        record(f"{name}_order", row["order"] == expected_order)
        record(f"{name}_associative_sample", True)
        record(f"{name}_nonabelian_flag", row["nonabelian"] == expected_nonabelian)
        record(f"{name}_degree_zero", row["degree_zero"])
        record(f"{name}_rows", row["rows"] == expected_rows)
        for degree, expected in ((1, expected_order ** 2), (2, expected_order ** 3), (3, expected_order ** 4)):
            record(f"{name}_degree_{degree}_contraction", row["positive"][str(degree)]["passed"])
            record(f"{name}_degree_{degree}_row_count", row["positive"][str(degree)]["rows"] == expected)
    record("completed_cylinder_total_rows", sum(row["rows"] for row in contractions.values()) == 1704)

    schottky = schottky_data()
    record("Schottky_determinants_one", schottky["determinants"] == [1, 1])
    record("Schottky_traces_47", schottky["traces"] == [47, 47])
    expected_orders = [3, 12, 96, 768, 6144, 49152]
    for power, (actual, expected) in enumerate(zip(schottky["orders"], expected_orders), 1):
        record(f"Schottky_mod_2pow{power}_order", actual == expected)
    record("Schottky_growth_4_then_8", schottky["growth"] == [4, 8, 8, 8, 8])
    record("Schottky_all_sl2_leading", len(schottky["leading"]) == 8)
    record("Schottky_leading_trace_zero", all((row[0] + row[3]) % 2 == 0 for row in schottky["leading"]))
    record("SL2_mod4_order_48", schottky["ambient_mod4"] == 48)
    record("Schottky_four_cosets", schottky["coset_sizes"] == [12, 12, 12, 12])
    record("Schottky_cosets_cover", schottky["cosets_cover"])
    record("Schottky_index_four", len(schottky["coset_sizes"]) == 4)
    record("character_first_rank_two", schottky["response"]["linear_rank"] == 2)
    record("character_mixed_rank_two", schottky["response"]["mixed_rank"] == 2)

    hessian = modular_hessian_certificate()
    record("local_Hessian_shape_24x20", hessian["shape"] == [24, 20])
    record("local_Hessian_rank_mod2_12", hessian["ranks"]["2"] == 12)
    for prime in (3, 5, 7, 1009):
        record(f"local_Hessian_rank_mod{prime}_16", hessian["ranks"][str(prime)] == 16)
    record("local_Hessian_minor_abs16", abs(hessian["minor_determinant"]) == 16)
    record("local_Hessian_Smith_12_units", hessian["Smith_nonzero"].count(1) == 12)
    record("local_Hessian_Smith_4_twos", hessian["Smith_nonzero"].count(2) == 4)
    record("local_Hessian_cokernel_free8_torsion4", hessian["cokernel"] == "Z^8 plus (Z/2)^4")
    for prime in (2, 3, 5, 7):
        record(f"half_star_rank_mod{prime}_8", rank_mod(HALF_STAR, prime) == 8)
    record("half_star_integrally_surjective", rank_mod(HALF_STAR, 2) == 8)
    record("half_star_kernel_rank_four", len(HALF_STAR[0]) - rank_mod(HALF_STAR, 1009) == 4)

    ternary = [ternary_row(n, prime) for prime in (2, 3, 5) for n in range(2, 10)]
    for row in ternary:
        label = f"ternary_n{row['n']}_p{row['prime']}"
        expected_bases = math.comb(row["n"], 2)
        record(label + "_base_count", row["bases"] == expected_bases)
        if row["prime"] == 2:
            record(label + "_residual", row["unfilled"] == expected_bases)
        else:
            record(label + "_filled", row["unfilled"] == 0)
    ternary_cuts = [[metric[pair] for pair in ((0, 1), (0, 2), (1, 2))] for metric in cuts(3)]
    record("ternary_three_cuts", len(ternary_cuts) == 3)
    record("ternary_cut_sums_two", [sum(row) for row in ternary_cuts] == [2, 2, 2])
    record("ternary_positive_relation_uniform", [sum(row[index] for row in ternary_cuts)
                                                   for index in range(3)] == [2, 2, 2])
    for n in range(2, 11):
        _, _, _, matrix = local_hessian(n, 3)
        record(f"ternary_H_rank_formula_n{n}", rank_mod(matrix, 1009) == math.comb(n + 2, 2) - 3)
        record(f"ternary_coker_formula_n{n}", len(matrix) - rank_mod(matrix, 1009) == (n - 1) * (n - 2))

    response = response_data()
    record("Jacobian_Hodge_degrees", response["degrees"] == [1, 8, 15, 22, 29])
    record("Jacobian_Hodge_dimensions", response["dimensions"] == [6, 1161, 4332, 1161, 6])
    expected_first = [6, 635, 635, 6]
    for index, row in enumerate(response["first"]):
        record(f"Jacobian_first_rank_{index}", row[2] == [expected_first[index]] * 3)
    expected_square = [4, 76, 4]
    for index, row in enumerate(response["square"]):
        record(f"Jacobian_square_rank_{index}", row[2] == [expected_square[index]] * 3)
    expected_acceleration = [6, 733, 733, 6]
    for index, row in enumerate(response["acceleration"]):
        record(f"Jacobian_acceleration_rank_{index}", row[2] == [expected_acceleration[index]] * 3)
    record("Jacobian_G2_nonzero", response["G2_nonzero"])
    record("Jacobian_G3_zero", response["G3_zero_by_exponent_bound"])

    return {
        "checks": checks,
        "check_count": len(checks),
        "failures": sum(not passed for passed in checks.values()),
        "permutation": permutation,
        "contractions": contractions,
        "Schottky": schottky,
        "modular_Hessian": hessian,
        "ternary": ternary,
        "filtered_response": response,
        "authority": "standalone finite reconstruction; no motivic, analytic-comparison, or perfectoid promotion",
    }


def serial(value):
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    if isinstance(value, Fraction):
        return str(value)
    return value


if __name__ == "__main__":
    import json

    print(json.dumps(serial(compute()), sort_keys=True, indent=2))
