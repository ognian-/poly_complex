#!/usr/bin/env python3
"""Independent dependency-free exact clients for Laurent cyclic actions."""
from __future__ import annotations

import argparse
import itertools
import json

from theory204_common import ROOT, finalize_panel, seal, write_json


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def shift(n):
    return [[int(row == (column + 1) % n) for column in range(n)] for row in range(n)]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def scale(c, a):
    return [[c * value for value in row] for row in a]


def power(a, exponent):
    n = len(a)
    if exponent < 0:
        # Every matrix used here is the cyclic permutation of order n.
        exponent %= n
    result, base = eye(n), a
    while exponent:
        if exponent & 1:
            result = mul(result, base)
        base = mul(base, base)
        exponent //= 2
    return result


def determinant(matrix):
    """Fraction-free Bareiss determinant."""
    a = [row[:] for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot = next((row for row in range(k, n) if a[row][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * value - a[i][k] * a[k][j]) // previous
        previous = value
    return sign * a[-1][-1]


def poly_add(left, right):
    size = max(len(left), len(right))
    return [(left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
            for i in range(size)]


def poly_mul(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    return result


def permutation_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation)) for j in range(i+1, len(permutation)))
    return -1 if inversions % 2 else 1


def characteristic(matrix):
    n = len(matrix)
    result = [0]
    for permutation in itertools.permutations(range(n)):
        term = [permutation_sign(permutation)]
        for row, column in enumerate(permutation):
            factor = [-matrix[row][column], int(row == column)]
            term = poly_mul(term, factor)
        result = poly_add(result, term)
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def inflate_matrix(m, n):
    return [[int(row % m == column) for column in range(m)] for row in range(n)]


def eval_laurent(coefficients, n):
    result, s = [[0] * n for _ in range(n)], shift(n)
    for exponent, coefficient in coefficients.items():
        result = add(result, scale(coefficient, power(s, exponent)))
    return result


def eval_polynomial(coefficients, matrix):
    n, result = len(matrix), [[0] * len(matrix) for _ in matrix]
    for degree, coefficient in coefficients.items():
        result = add(result, scale(coefficient, power(matrix, degree)))
    return result


def sylvester_resultant(left, right):
    m, n = max(left), max(right)
    left_row = [left.get(degree, 0) for degree in range(m, -1, -1)]
    right_row = [right.get(degree, 0) for degree in range(n, -1, -1)]
    matrix = []
    for offset in range(n):
        matrix.append([0]*offset + left_row + [0]*(n-1-offset))
    for offset in range(m):
        matrix.append([0]*offset + right_row + [0]*(m-1-offset))
    return determinant(matrix)


def build(write=False):
    orders, characteristic_rows = {}, {}
    for n in range(1, 9):
        s = shift(n)
        orders[str(n)] = power(s, n) == eye(n)
        characteristic_rows[str(n)] = characteristic(s)
    cover_failures = []
    for m in range(1, 7):
        for n in range(m, 13, m):
            inclusion = inflate_matrix(m, n)
            for exponent in range(-12, 13):
                if mul(power(shift(n), exponent), inclusion) != mul(inclusion, power(shift(m), exponent)):
                    cover_failures.append([m, n, exponent])
    polys = ({0: 2, 1: -3}, {-2: 1, 0: 4, 3: 2}, {-3: -1, -1: 2, 2: 1})
    multiplicative = []
    for n in range(1, 7):
        product = {}
        for i, a in polys[0].items():
            for j, b in polys[1].items():
                product[i+j] = product.get(i+j, 0) + a*b
        multiplicative.append(mul(eval_laurent(polys[0], n), eval_laurent(polys[1], n)) ==
                              eval_laurent(product, n))
    named_polys = (("X-2", {1: 1, 0: -2}), ("X2+X+2", {2: 1, 1: 1, 0: 2}),
                   ("X3-2X+3", {3: 1, 1: -2, 0: 3}))
    resultant_clients = []
    for n in range(1, 7):
        cyclotomic_carrier = {n: 1, 0: -1}
        for name, polynomial in named_polys:
            det = determinant(eval_polynomial(polynomial, shift(n)))
            resultant_clients.append({"n": n, "p": name, "det": det,
                                      "resultant": sylvester_resultant(cyclotomic_carrier, polynomial)})
    packet = seal({"schema": "Theory204-Laurent-exact-clients-v1", "orders": orders,
        "characteristic_coefficients_low_to_high": characteristic_rows,
        "cover_exponent_range": [-12, 12], "cover_failures": cover_failures,
        "laurent_multiplicativity": multiplicative, "resultant_clients": resultant_clients,
        "scope": "independent exact finite controls; uniform theorems come only from Lean"})
    checks = {"orders_one_through_eight": all(orders.values()),
        "characteristic_pattern_one_through_eight": all(
            coefficients == [-1] + [0]*(int(n)-1) + [1]
            for n, coefficients in characteristic_rows.items()),
        "negative_cover_powers": not cover_failures,
        "laurent_multiplicativity": all(multiplicative),
        "arbitrary_polynomial_resultants": all(row["det"] == row["resultant"] for row in resultant_clients),
        "orientation_retained": next(row for row in resultant_clients if row["n"] == 3 and row["p"] == "X-2")["det"] == -7}
    panel = finalize_panel({"schema": "Theory204-Laurent-client-panel-v1",
                            "packet_digest": packet["digest"]}, checks)
    if write:
        write_json(ROOT / "theory204-laurent-exact-clients.json", packet)
        write_json(ROOT / "theory204-laurent-client-panel.json", panel)
    return panel


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))

if __name__ == "__main__": main()
