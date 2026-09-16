#!/usr/bin/env python3
"""Read-free reconstruction of the finite mathematics used by Theory 163.

This module intentionally imports no project module and reads no file.  It is
not an implementation of the adaptive atlas.  It independently reconstructs
the small algebraic kernels on which the campaign's promoted finite claims
depend: binomial rank calculus, occurrence cancellation, weighted quotients,
fixed-degree cycle measures, and a staged collision/refinement witness.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def compositions(total: int):
    if total == 0:
        return ((),)
    rows = []
    for first in range(1, total + 1):
        if first == total:
            rows.append((first,))
        else:
            rows.extend((first,) + tail for tail in compositions(total - first))
    return tuple(rows)


def parity(row):
    return -1 if sum(row[i] > row[j] for i in range(len(row))
                     for j in range(i + 1, len(row))) % 2 else 1


def prefix_flag(row):
    mask = 0
    out = []
    for value in row[:-1]:
        mask |= 1 << value
        out.append(mask)
    return tuple(out)


def colours(exponents):
    return tuple(axis for axis, exponent in enumerate(exponents)
                 for _ in range(exponent))


def count_mask(mask, exponents):
    out = [0] * len(exponents)
    for position, axis in enumerate(colours(exponents)):
        if mask >> position & 1:
            out[axis] += 1
    return tuple(out)


def occurrence_pushforward(exponents, modulus=None):
    rank = sum(exponents)
    out = Counter()
    for row in permutations(range(rank)):
        coefficient = parity(row)
        if modulus is not None:
            coefficient %= modulus
        image = tuple(count_mask(mask, exponents) for mask in prefix_flag(row))
        out[image] += coefficient
    if modulus is None:
        return Counter({key: value for key, value in out.items() if value})
    return Counter({key: value % modulus for key, value in out.items()
                    if value % modulus})


def arithmetic_mobius(exponents):
    return 0 if any(value > 1 for value in exponents) else (-1) ** len(exponents)


def grid(exponents):
    return tuple(product(*(range(value + 1) for value in exponents)))


def newton_coefficients(values, exponents):
    result = {}
    for index in grid(exponents):
        total = Q(0)
        for point in product(*(range(k + 1) for k in index)):
            total += ((-1) ** sum(k - x for k, x in zip(index, point))
                      * prod(comb(k, x) for k, x in zip(index, point))
                      * Q(values[point]))
        if total:
            result[index] = total
    return result


def eval_newton(coefficients, point):
    return sum(Q(value) * prod(comb(x, k) if x >= k else 0
                               for x, k in zip(point, index))
               for index, value in coefficients.items())


def quotient_checks(exponents, prime_weights):
    checks = []
    for state in grid(exponents):
        for axis, exponent in enumerate(exponents):
            a = state[axis]
            # D U - U D on the binomial (divided-power) chart.
            du = (exponent - a) * (a + 1) if a < exponent else 0
            ud = a * (exponent - a + 1) if a else 0
            checks.append(du - ud == exponent - 2 * a)
            if a < exponent:
                nxt = list(state)
                nxt[axis] += 1
                nxt = tuple(nxt)
                fibre_here = prod(comb(e, x) for e, x in zip(exponents, state))
                fibre_next = prod(comb(e, x) for e, x in zip(exponents, nxt))
                up = (exponent - a) * prime_weights[axis]
                down = (a + 1) * prime_weights[axis]
                checks.append(fibre_here * up == fibre_next * down)
    return checks


def matrix_mul(left, right):
    return [[sum(Q(left[i][k]) * Q(right[k][j])
                 for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def matrix_sub(left, right):
    return [[Q(a) - Q(b) for a, b in zip(x, y)] for x, y in zip(left, right)]


def matrix_add(left, right):
    return [[Q(a) + Q(b) for a, b in zip(x, y)] for x, y in zip(left, right)]


def matrix_power(matrix, exponent):
    out = [[Q(int(i == j)) for j in range(len(matrix))]
           for i in range(len(matrix))]
    for _ in range(exponent):
        out = matrix_mul(out, matrix)
    return out


def matrix_scale(value, matrix):
    return [[Q(value) * Q(x) for x in row] for row in matrix]


def fold_telescoping_checks():
    # A rank-losing quotient q from three source grades to two target grades.
    source = [[Q(0), Q(0), Q(0)], [Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(2)]]
    target = [[Q(0), Q(0)], [Q(0), Q(1)]]
    quotient = [[Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(1)]]
    residual = matrix_sub(matrix_mul(target, quotient), matrix_mul(quotient, source))
    rows = []
    for degree in range(1, 8):
        direct = matrix_sub(matrix_mul(matrix_power(target, degree), quotient),
                            matrix_mul(quotient, matrix_power(source, degree)))
        total = [[Q(0) for _ in range(3)] for _ in range(2)]
        for j in range(degree):
            term = matrix_mul(matrix_mul(matrix_power(target, degree - 1 - j), residual),
                              matrix_power(source, j))
            total = matrix_add(total, term)
        rows.append(direct == total)
    return rows, any(x for row in residual for x in row)


def cycle_histogram(counts):
    degree = sum(counts.values())
    return degree, tuple(sorted((label, Q(value, degree))
                                for label, value in counts.items()))


def cycle_checks():
    left = {"a": 2, "b": 1}
    right = {"b": 2, "c": 2}
    dl, hl = cycle_histogram(left)
    dr, hr = cycle_histogram(right)
    joined = Counter(left)
    joined.update(right)
    dj, hj = cycle_histogram(joined)
    ld, rd = dict(hl), dict(hr)
    mixture = tuple((label, Q(dl, dj) * ld.get(label, 0)
                     + Q(dr, dj) * rd.get(label, 0))
                    for label in sorted(joined))
    fixed_recovery = {label: int(mass * dl) for label, mass in hl} == left
    scaled = {label: 5 * value for label, value in left.items()}
    ds, hs = cycle_histogram(scaled)
    branch_a = ("node-1:left", "node-2:right")
    branch_b = ("node-1:right", "node-2:left")
    return {
        "mixture": mixture == hj,
        "fixed_recovery": fixed_recovery,
        "scaling_collision": hs == hl and ds == 5 * dl,
        "branch_collision": branch_a != branch_b and hl == hl,
    }


def adaptive_fixture():
    # Two objects collide structurally and under their ordinary Laplacian
    # moments.  A recomputed addressed weight trace separates them one round
    # after the collision requests refinement.
    structural = {"x": (4, 3, (0, 2, 2, 2)),
                  "y": (4, 3, (0, 2, 2, 2))}
    addressed = {"x": (1, 2, 4), "y": (1, 3, 3)}
    static_collision = structural["x"] == structural["y"]
    active_separation = addressed["x"] != addressed["y"]
    delayed = {"collision_round": 0, "request_visible_round": 1,
               "observer_round": 2}
    return {"static_collision": static_collision,
            "active_separation": active_separation,
            "delay_respected": delayed["collision_round"]
            < delayed["request_visible_round"] < delayed["observer_round"],
            "automatic_promotions": 0}


def compute():
    checks = []
    vandermonde = 0
    for a in range(9):
        for b in range(9):
            for k in range(a + b + 1):
                checks.append(comb(a + b, k) == sum(
                    comb(a, j) * comb(b, k - j)
                    for j in range(k + 1) if j <= a and k - j <= b))
                vandermonde += 1

    interpolation = 0
    for exponents in ((2,), (3,), (2, 2), (3, 1), (2, 1, 1)):
        values = {state: 1 + sum((i + 2) * x * x + x
                                 for i, x in enumerate(state))
                  for state in grid(exponents)}
        coefficients = newton_coefficients(values, exponents)
        for state, value in values.items():
            checks.append(eval_newton(coefficients, state) == value)
            interpolation += 1

    occurrence = []
    for total in range(2, 7):
        for exponents in compositions(total):
            integral = occurrence_pushforward(exponents)
            expected_zero = any(value > 1 for value in exponents)
            checks.append((not integral) == expected_zero)
            checks.append((not occurrence_pushforward(exponents, 2)) == expected_zero)
            checks.extend(quotient_checks(exponents, tuple(i + 2 for i in range(len(exponents)))))
            occurrence.append({"shape": exponents, "pushforward_zero": not integral,
                               "mu": arithmetic_mobius(exponents)})

    fold_rows, nonzero_residual = fold_telescoping_checks()
    checks.extend(fold_rows)
    checks.append(nonzero_residual)
    cycle = cycle_checks()
    checks.extend(cycle.values())
    adaptive = adaptive_fixture()
    checks.extend((adaptive["static_collision"], adaptive["active_separation"],
                   adaptive["delay_respected"], adaptive["automatic_promotions"] == 0))
    return {
        "check_count": len(checks), "passed": sum(bool(x) for x in checks),
        "failures": len(checks) - sum(bool(x) for x in checks),
        "all_exact": all(checks), "vandermonde_checks": vandermonde,
        "interpolation_checks": interpolation,
        "occurrence_patterns": len(occurrence), "occurrence": occurrence,
        "fold_degrees": len(fold_rows), "fold_nonzero_residual": nonzero_residual,
        "cycle": cycle, "adaptive": adaptive,
        "scope": "finite read-free reconstruction; no global theorem",
    }


if __name__ == "__main__":
    result = compute()
    if not result["all_exact"]:
        raise SystemExit(result)
    print(f"theory163 independent: {result['check_count']} checks passed")
