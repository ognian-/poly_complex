"""Exact finite exponential-family utilities for Works 1230 onward.

The functions evaluate jets at a positive rational base measure.  Coordinates
are sufficient statistics; logarithmic parameter derivatives are therefore
joint cumulants.  No graph or historical campaign builder is invoked here.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations


Q = Fraction


def set_partitions(size):
    if size == 0:
        yield ()
        return
    for partition in set_partitions(size - 1):
        yield partition + ((size - 1,),)
        for index in range(len(partition)):
            yield partition[:index] + (partition[index] + (size - 1,),) + partition[index + 1:]


def probabilities(weights):
    total = sum((Q(value) for value in weights), Q(0))
    if total <= 0:
        raise ValueError("a positive finite base measure is required")
    return tuple(Q(value) / total for value in weights)


def raw_moment(support, weights, coordinates):
    probs = probabilities(weights)
    return sum((
        probability * product(row[index] for index in coordinates)
        for row, probability in zip(support, probs)
        for product in (lambda values: _product(values),)
    ), Q(0))


def _product(values):
    answer = Q(1)
    for value in values:
        answer *= Q(value)
    return answer


def joint_cumulant(support, weights, coordinates):
    """Joint cumulant by the exact moment/partition formula."""
    total = Q(0)
    for partition in set_partitions(len(coordinates)):
        coefficient = Q((-1) ** (len(partition) - 1))
        factorial = 1
        for value in range(2, len(partition)):
            factorial *= value
        coefficient *= factorial
        block_moments = (
            raw_moment(support, weights, tuple(coordinates[position] for position in block))
            for block in partition
        )
        total += coefficient * _product(block_moments)
    return total


def cumulant_tensor(support, weights, order):
    dimension = len(support[0])
    if order == 1:
        return tuple(joint_cumulant(support, weights, (i,)) for i in range(dimension))
    if order == 2:
        return tuple(tuple(joint_cumulant(support, weights, (i, j)) for j in range(dimension)) for i in range(dimension))
    if order == 3:
        return tuple(tuple(tuple(joint_cumulant(support, weights, (i, j, k)) for k in range(dimension)) for j in range(dimension)) for i in range(dimension))
    if order == 4:
        return tuple(tuple(tuple(tuple(joint_cumulant(support, weights, (i, j, k, l)) for l in range(dimension)) for k in range(dimension)) for j in range(dimension)) for i in range(dimension))
    raise ValueError("tensor materialization is limited to orders one through four")


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def matmul(left, right):
    right_t = transpose(right)
    return tuple(tuple(sum((Q(a) * Q(b) for a, b in zip(row, column)), Q(0)) for column in right_t) for row in left)


def determinant(matrix):
    rows = [list(map(Q, row)) for row in matrix]
    value = Q(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows)) if rows[row][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            rows[pivot], rows[column] = rows[column], rows[pivot]
            value = -value
        pivot_value = rows[column][column]
        value *= pivot_value
        for row in range(column + 1, len(rows)):
            scale = rows[row][column] / pivot_value
            for entry in range(column, len(rows)):
                rows[row][entry] -= scale * rows[column][entry]
    return value


def rank(matrix):
    if not matrix:
        return 0
    rows = [list(map(Q, row)) for row in matrix]
    result = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(result, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[result], rows[pivot] = rows[pivot], rows[result]
        pivot_value = rows[result][column]
        rows[result] = [value / pivot_value for value in rows[result]]
        for row in range(len(rows)):
            if row != result and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [value - scale * pivot_entry for value, pivot_entry in zip(rows[row], rows[result])]
        result += 1
        if result == len(rows):
            break
    return result


def nullspace(matrix):
    """Return a rational basis for the right kernel of a rectangular matrix."""
    if not matrix:
        return ()
    rows = [list(map(Q, row)) for row in matrix]
    row_count = len(rows)
    column_count = len(rows[0])
    pivots = []
    pivot_row = 0
    for column in range(column_count):
        pivot = next((row for row in range(pivot_row, row_count) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        pivot_value = rows[pivot_row][column]
        rows[pivot_row] = [value / pivot_value for value in rows[pivot_row]]
        for row in range(row_count):
            if row != pivot_row and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [value - scale * pivot_entry for value, pivot_entry in zip(rows[row], rows[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == row_count:
            break
    free = [column for column in range(column_count) if column not in pivots]
    basis = []
    for free_column in free:
        vector = [Q(0)] * column_count
        vector[free_column] = Q(1)
        for row, pivot_column in enumerate(pivots):
            vector[pivot_column] = -rows[row][free_column]
        basis.append(tuple(vector))
    return tuple(basis)


def inverse(matrix):
    size = len(matrix)
    rows = [list(map(Q, row)) + [Q(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        pivot_value = rows[column][column]
        rows[column] = [value / pivot_value for value in rows[column]]
        for row in range(size):
            if row != column and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [value - scale * pivot_entry for value, pivot_entry in zip(rows[row], rows[column])]
    return tuple(tuple(row[size:]) for row in rows)


def inertia(matrix):
    """Exact inertia (positive, negative, zero) by symmetric congruence."""
    rows = [list(map(Q, row)) for row in matrix]
    positive = negative = zero = 0
    while rows:
        size = len(rows)
        diagonal = next((index for index in range(size) if rows[index][index]), None)
        if diagonal is not None:
            if diagonal:
                rows[0], rows[diagonal] = rows[diagonal], rows[0]
                for row in rows:
                    row[0], row[diagonal] = row[diagonal], row[0]
            pivot = rows[0][0]
            positive += pivot > 0
            negative += pivot < 0
            rows = [[rows[i][j] - rows[i][0] * rows[0][j] / pivot for j in range(1, size)] for i in range(1, size)]
            continue
        off_diagonal = next(((i, j) for i in range(size) for j in range(i + 1, size) if rows[i][j]), None)
        if off_diagonal is None:
            zero += size
            break
        first, second = off_diagonal
        order = [first, second] + [index for index in range(size) if index not in (first, second)]
        rows = [[rows[i][j] for j in order] for i in order]
        pivot = rows[0][1]
        positive += 1
        negative += 1
        rows = [[
            rows[i][j] - (rows[i][0] * rows[1][j] + rows[i][1] * rows[0][j]) / pivot
            for j in range(2, size)
        ] for i in range(2, size)]
    return positive, negative, zero


def affine_rank(support):
    origin = support[0]
    return rank(tuple(tuple(Q(value) - Q(base) for value, base in zip(row, origin)) for row in support[1:]))


def coordinate_subfamily(support, indices):
    return tuple(tuple(row[index] for index in indices) for row in support)


def independent_coordinate_set(support):
    """Greedily choose coordinates realizing the support's affine rank."""
    target = affine_rank(support)
    chosen = ()
    for index in range(len(support[0])):
        candidate = chosen + (index,)
        if affine_rank(coordinate_subfamily(support, candidate)) > len(chosen):
            chosen = candidate
        if len(chosen) == target:
            return chosen
    return chosen


def principal(matrix, indices):
    return tuple(tuple(matrix[i][j] for j in indices) for i in indices)


def all_minors(matrix, size):
    for rows in combinations(range(len(matrix)), size):
        for columns in combinations(range(len(matrix[0])), size):
            yield rows, columns, tuple(tuple(matrix[i][j] for j in columns) for i in rows)


def qstring(value):
    value = Q(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def nested_qstrings(value):
    if isinstance(value, (tuple, list)):
        return tuple(nested_qstrings(item) for item in value)
    return qstring(value)
