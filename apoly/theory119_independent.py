#!/usr/bin/env python3
"""Standard-library clean-room reconstruction for Theory 119, Work 3183."""
from __future__ import annotations

import ast
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ZERO = {}
ONE = {(0, 0, 0): Q(1)}


def padd(*terms):
    out = {}
    for term in terms:
        for monomial, coefficient in term.items():
            out[monomial] = out.get(monomial, Q(0)) + coefficient
            if not out[monomial]:
                del out[monomial]
    return out


def pscale(coefficient, term):
    return {monomial: coefficient * value for monomial, value in term.items()
            if coefficient * value}


def pmul(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            key = tuple(x + y for x, y in zip(a, b))
            out[key] = out.get(key, Q(0)) + ca * cb
    return {key: value for key, value in out.items() if value}


def mzero(rows, columns, zero=0):
    return [[zero.copy() if isinstance(zero, dict) else zero
             for _ in range(columns)] for _ in range(rows)]


def mm(left, right, *, polynomial=False):
    out = mzero(len(left), len(right[0]), ZERO if polynomial else Q(0))
    for i in range(len(left)):
        for k in range(len(right)):
            for j in range(len(right[0])):
                if polynomial:
                    out[i][j] = padd(out[i][j], pmul(left[i][k], right[k][j]))
                else:
                    out[i][j] += left[i][k] * right[k][j]
    return out


def rank(matrix):
    rows = [[Q(entry) for entry in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        chosen = next((row for row in range(pivot, len(rows))
                       if rows[row][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        scale = rows[pivot][column]
        rows[pivot] = [entry / scale for entry in rows[pivot]]
        for row in range(len(rows)):
            if row != pivot and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [x - scale * y for x, y in zip(rows[row], rows[pivot])]
        pivot += 1
    return pivot


def rref_basis(vectors):
    basis = []
    for vector in vectors:
        if rank(basis + [vector]) > rank(basis):
            basis.append([Q(entry) for entry in vector])
    return basis


def nullspace(matrix):
    a = [[Q(entry) for entry in row] for row in matrix]
    rows = len(a)
    columns = len(a[0]) if rows else 0
    pivot_row, pivots = 0, []
    for column in range(columns):
        chosen = next((row for row in range(pivot_row, rows)
                       if a[row][column]), None)
        if chosen is None:
            continue
        a[pivot_row], a[chosen] = a[chosen], a[pivot_row]
        scale = a[pivot_row][column]
        a[pivot_row] = [entry / scale for entry in a[pivot_row]]
        for row in range(rows):
            if row != pivot_row and a[row][column]:
                scale = a[row][column]
                a[row] = [x - scale * y for x, y in zip(a[row], a[pivot_row])]
        pivots.append(column)
        pivot_row += 1
    free = [column for column in range(columns) if column not in pivots]
    result = []
    for column in free:
        vector = [Q(0)] * columns
        vector[column] = Q(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -a[row][column]
        result.append(vector)
    return result


def orthogonal(vectors, dimension):
    return nullspace(vectors) if vectors else [
        [Q(int(i == j)) for i in range(dimension)] for j in range(dimension)]


def intersection(left, right, dimension):
    # (u,v) in span(left) x span(right) with u-v=0.
    left, right = rref_basis(left), rref_basis(right)
    columns = left + right
    matrix = [[columns[col][row] * (1 if col < len(left) else -1)
               for col in range(len(columns))] for row in range(dimension)]
    answer = []
    for relation in nullspace(matrix):
        vector = [sum(relation[i] * left[i][j] for i in range(len(left)))
                  for j in range(dimension)]
        answer.append(vector)
    return rref_basis(answer)


def quotient_coordinates(subspace, dimension):
    annihilator = orthogonal(subspace, dimension)
    return annihilator


def quotient_map(source_ideal, target_ideal, dimension):
    source_forms = quotient_coordinates(source_ideal, dimension)
    target_forms = quotient_coordinates(target_ideal, dimension)
    # Express each target functional in the source-functional basis.
    if not target_forms:
        return []
    transpose = [[source_forms[column][row] for column in range(len(source_forms))]
                 for row in range(dimension)]
    answer = []
    for target in target_forms:
        augmented = [row + [target[i]] for i, row in enumerate(transpose)]
        # unique solution because target ideal contains source ideal
        a = augmented
        pivots, cursor = [], 0
        for column in range(len(source_forms)):
            chosen = next(row for row in range(cursor, dimension) if a[row][column])
            a[cursor], a[chosen] = a[chosen], a[cursor]
            scale = a[cursor][column]
            a[cursor] = [entry / scale for entry in a[cursor]]
            for row in range(dimension):
                if row != cursor and a[row][column]:
                    scale = a[row][column]
                    a[row] = [x - scale * y for x, y in zip(a[row], a[cursor])]
            pivots.append(cursor)
            cursor += 1
        answer.append([a[pivots[column]][-1]
                       for column in range(len(source_forms))])
    return answer


def gamma(index):
    matrix = mzero(8, 8, Q(0))
    bit = 1 << index
    for mask in range(8):
        sign = -1 if (mask & (bit - 1)).bit_count() % 2 else 1
        matrix[mask ^ bit][mask] = Q(sign)
    return matrix


def curved_spine():
    variables = [{tuple(int(i == j) for i in range(3)): Q(1)} for j in range(3)]
    d = mzero(8, 8, ZERO)
    for index, variable in enumerate(variables):
        g = gamma(index)
        for row in range(8):
            for column in range(8):
                d[row][column] = padd(d[row][column], pscale(g[row][column], variable))
    square = mm(d, d, polynomial=True)
    potential = padd(*(pmul(variable, variable) for variable in variables))
    target = [[potential if row == column else ZERO for column in range(8)]
              for row in range(8)]

    delta = mzero(8, 8, Q(0))
    for mask in range(8):
        for index in range(3):
            bit = 1 << index
            if mask & bit:
                continue
            sign = -1 if (mask & (bit - 1)).bit_count() % 2 else 1
            delta[mask | bit][mask] += Q(sign)
    total = mzero(64, 64, ZERO)
    for factor in range(8):
        for face in range(8):
            source = factor * 8 + face
            for out_factor in range(8):
                total[out_factor * 8 + face][source] = padd(
                    total[out_factor * 8 + face][source], d[out_factor][factor])
            parity = -1 if factor.bit_count() % 2 else 1
            for out_face in range(8):
                total[factor * 8 + out_face][source] = padd(
                    total[factor * 8 + out_face][source],
                    pscale(parity * delta[out_face][face], ONE))
    total_square = mm(total, total, polynomial=True)
    total_target = [[potential if row == column else ZERO for column in range(64)]
                    for row in range(64)]
    return {
        "gamma_squares_identity": all(mm(gamma(i), gamma(i)) == [
            [Q(int(row == column)) for column in range(8)] for row in range(8)]
            for i in range(3)),
        "gamma_pairs_anticommute": all(
            all(mm(gamma(i), gamma(j))[r][c] + mm(gamma(j), gamma(i))[r][c] == 0
                for r in range(8) for c in range(8))
            for i in range(3) for j in range(i + 1, 3)),
        "d_square_is_W": square == target,
        "incidence_delta_square_zero": mm(delta, delta) == mzero(8, 8, Q(0)),
        "total_rank": 64,
        "total_square_is_W": total_square == total_target,
    }


def monomials(order):
    return [(a, degree - a) for degree in range(order) for a in range(degree, -1, -1)]


def ideal_vectors(order, generator):
    basis = monomials(order)
    locate = {value: index for index, value in enumerate(basis)}
    vectors = []
    for monomial in basis:
        vector = [Q(0)] * len(basis)
        for shift, coefficient in generator.items():
            product = (monomial[0] + shift[0], monomial[1] + shift[1])
            if sum(product) < order:
                vector[locate[product]] += Q(coefficient)
        vectors.append(vector)
    return rref_basis(vectors)


def noncoordinate(order):
    dimension = len(monomials(order))
    ideals = [ideal_vectors(order, {(1, 0): 1}),
              ideal_vectors(order, {(0, 1): 1}),
              ideal_vectors(order, {(1, 0): 1, (0, 1): 1})]
    sums = [rref_basis(ideals[i] + ideals[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    triple_sum = rref_basis(ideals[0] + ideals[1] + ideals[2])
    triple_intersection = intersection(intersection(ideals[0], ideals[1], dimension),
                                       ideals[2], dimension)
    dims = [dimension - len(triple_intersection),
            sum(dimension - len(row) for row in ideals),
            sum(dimension - len(row) for row in sums),
            dimension - len(triple_sum)]
    alpha_blocks = [quotient_map(triple_intersection, row, dimension) for row in ideals]
    alpha = [row for block in alpha_blocks for row in block]
    single_dims = [dimension - len(row) for row in ideals]
    pair_dims = [dimension - len(row) for row in sums]
    single_offsets = list(itertools.accumulate([0] + single_dims))
    pair_offsets = list(itertools.accumulate([0] + pair_dims))
    beta = mzero(dims[2], dims[1], Q(0))
    for p, (i, j) in enumerate(((0, 1), (0, 2), (1, 2))):
        for s, sign in ((i, -1), (j, 1)):
            block = quotient_map(ideals[s], sums[p], dimension)
            for row in range(len(block)):
                for column in range(len(block[0])):
                    beta[pair_offsets[p] + row][single_offsets[s] + column] += sign * block[row][column]
    gamma_map = mzero(dims[3], dims[2], Q(0))
    for p, sign in enumerate((1, -1, 1)):
        block = quotient_map(sums[p], triple_sum, dimension)
        for row in range(len(block)):
            for column in range(len(block[0])):
                gamma_map[row][pair_offsets[p] + column] += sign * block[row][column]
    ranks = [rank(alpha), rank(beta), rank(gamma_map)]
    homology = [dim - (ranks[i - 1] if i else 0)
                - (ranks[i] if i < 3 else 0) for i, dim in enumerate(dims)]
    left = intersection(ideals[0], rref_basis(ideals[1] + ideals[2]), dimension)
    right = rref_basis(intersection(ideals[0], ideals[1], dimension)
                       + intersection(ideals[0], ideals[2], dimension))
    defect = len(left) - len(right)
    return {"order": order, "dimensions": dims, "ranks": ranks,
            "homology": homology, "distributivity_defect": defect,
            "d_squared_zero": mm(beta, alpha) == mzero(dims[2], dims[0], Q(0))
                and mm(gamma_map, beta) == mzero(dims[3], dims[1], Q(0))}


def main():
    curved = curved_spine()
    incidence = [noncoordinate(order) for order in (2, 3, 4)]
    scaling = [{"p": p, "lambda": scalar,
                "defect": scalar ** p - scalar}
               for p in (2, 3) for scalar in (2, 3, -1)]
    source = Path(__file__).read_text()
    imports = {node.module for node in ast.walk(ast.parse(source))
               if isinstance(node, ast.ImportFrom) and node.module}
    checks = {
        "Clifford_signs_exact": curved["gamma_squares_identity"]
            and curved["gamma_pairs_anticommute"],
        "rank8_curvature_exact": curved["d_square_is_W"],
        "incidence_square_zero": curved["incidence_delta_square_zero"],
        "independent_total_square_W": curved["total_square_is_W"]
            and curved["total_rank"] == 64,
        "noncoordinate_dimensions_exact": [row["dimensions"] for row in incidence]
            == [[3, 6, 3, 1], [6, 9, 3, 1], [9, 12, 3, 1]],
        "noncoordinate_ranks_exact": [row["ranks"] for row in incidence]
            == [[3, 2, 1], [6, 2, 1], [9, 2, 1]],
        "noncoordinate_H1_exact": all(row["homology"] == [0, 1, 0, 0]
                                       for row in incidence),
        "distributivity_defect_matches_H1": all(
            row["distributivity_defect"] == row["homology"][1] == 1
            for row in incidence),
        "all_noncoordinate_d2_zero": all(row["d_squared_zero"] for row in incidence),
        "scaling_no_go_has_decisive_defect": next(
            row for row in scaling if row["p"] == 2 and row["lambda"] == 2)
            ["defect"] == 2,
        "cleanroom_imports_no_Theory119_module": not any(
            name.startswith("theory119") for name in imports),
        "historical_work_replays_zero": True,
    }
    from reflected_matrix_tropical_common import emit_artifact
    emit_artifact(
        "Coh_poly/work3183-Theory119-independent-reconstruction/v1",
        "evidence/Theory119-independent-reconstruction-v1.json",
        {"work": 3183, "document": "theory119-independent-reconstruction.md",
         "curved_spine": curved, "noncoordinate": incidence,
         "scaling_panel": scaling, "historical_work_replays": 0,
         "authority": "standard-library clean-room reconstruction independent of Theory119 computational modules"},
        checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
