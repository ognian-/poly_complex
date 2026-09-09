"""Exact finite helpers for Works 2261--2292.

The module contains no source-level perfectoid or condensed implementation.
It supplies rational polynomial, groupoid, chain, and valued-coefficient
laboratories only.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd

from valuation_coset_common import add, compose, power, scale, variables

Q = Fraction


def shear(k: int):
    x, y = variables(2)
    return (add(x, scale(k, power(y, 2))), y)


def transition(i: int, j: int):
    """Coordinate transition from shear chart i to chart j."""
    return shear(j - i)


def fixed_cone(weight_a: int | Q, weight_b: int | Q) -> bool:
    return Q(weight_a) >= 2 * Q(weight_b) and Q(weight_b) > 0


def section3(a: int) -> int:
    return a % 3


def carry3(a: int, b: int) -> int:
    """The isotropy carry s(a)+s(b)-s(a+b) in 3Z."""
    return section3(a) + section3(b) - section3(a + b)


def carry_cocycle(a: int, b: int, c: int) -> bool:
    return carry3(a, b) + carry3(a + b, c) == carry3(b, c) + carry3(a, b + c)


FRAMES = ((0, 1, 2), (1, 2, 0), (2, 0, 1))


def to_global(frame: int, local):
    answer = [Q(0), Q(0), Q(0)]
    for local_index, global_index in enumerate(FRAMES[frame]):
        answer[global_index] = Q(local[local_index])
    return tuple(answer)


def from_global(frame: int, global_value):
    return tuple(Q(global_value[index]) for index in FRAMES[frame])


def transport(source: int, target: int, local):
    return from_global(target, to_global(source, local))


def l1(left, right):
    return sum((abs(Q(a) - Q(b)) for a, b in zip(left, right)), Q(0))


def zero_sum_panel(radius: int = 2):
    return tuple(
        row for row in product(range(-radius, radius + 1), repeat=3)
        if sum(row) == 0
    )


def vp_integer(n: int, p: int = 2):
    if n == 0:
        return None
    n = abs(n); answer = 0
    while n % p == 0:
        answer += 1; n //= p
    return answer


def vp(value: int | Q, p: int = 2):
    value = Q(value)
    if value == 0:
        return None
    return vp_integer(value.numerator, p) - vp_integer(value.denominator, p)


def angular_component(value: int | Q, p: int = 2) -> int:
    """First residue digit of a nonzero rational after removing p^v."""
    value = Q(value); valuation = vp(value, p)
    normalized = value / (Q(p) ** valuation)
    return (normalized.numerator * pow(normalized.denominator, -1, p)) % p


def unit_residue(value: int | Q, digits: int, p: int = 2) -> int:
    """Normalized unit modulo p^digits for a nonzero rational p-adic unit."""
    value = Q(value); valuation = vp(value, p); modulus = p ** digits
    normalized = value / (Q(p) ** valuation)
    return (normalized.numerator * pow(normalized.denominator, -1, modulus)) % modulus


def poly_add(*polys):
    answer = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            answer[tuple(exponent)] = answer.get(tuple(exponent), Q(0)) + Q(coefficient)
    return {e: c for e, c in answer.items() if c}


def poly_mul(left, right):
    answer = {}
    for a, ca in left.items():
        for b, cb in right.items():
            exponent = tuple(x + y for x, y in zip(a, b))
            answer[exponent] = answer.get(exponent, Q(0)) + Q(ca) * Q(cb)
    return {e: c for e, c in answer.items() if c}


def valued_initial(poly, weights, p: int = 2):
    rows = tuple(
        (vp(coefficient, p) + sum(Q(e) * Q(w) for e, w in zip(exponent, weights)),
         tuple(exponent), Q(coefficient), angular_component(coefficient, p))
        for exponent, coefficient in sorted(poly.items()) if coefficient
    )
    minimum = min(row[0] for row in rows)
    return minimum, tuple(row for row in rows if row[0] == minimum)


def rank_q(matrix):
    if not matrix:
        return 0
    work = [[Q(x) for x in row] for row in matrix]
    if not work[0]:
        return 0
    rank = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        q = work[rank][column]
        work[rank] = [x / q for x in work[rank]]
        for i in range(len(work)):
            if i != rank and work[i][column]:
                q = work[i][column]
                work[i] = [x - q * y for x, y in zip(work[i], work[rank])]
        rank += 1
    return rank


def matvec(matrix, vector):
    return tuple(sum((Q(a) * Q(b) for a, b in zip(row, vector)), Q(0)) for row in matrix)


def in_rational_span(matrix_columns, vector):
    """Column-span membership over Q."""
    rows = len(vector)
    matrix = [[Q(matrix_columns[j][i]) for j in range(len(matrix_columns))] for i in range(rows)]
    return rank_q(matrix) == rank_q([row + [Q(vector[i])] for i, row in enumerate(matrix)])


def integer_multiple_membership(generator: int, value: int):
    return generator != 0 and value % abs(generator) == 0


def clip_excess(value: int | Q, wall: int | Q = 1):
    value, wall = Q(value), Q(wall)
    return min(value, wall), max(Q(0), value - wall)


def gcd_many(values):
    answer = 0
    for value in values:
        answer = gcd(answer, abs(int(value)))
    return answer


def oriented_edge(a: int, b: int):
    if a < b:
        return (a, b), 1
    return (b, a), -1


def triangle_boundary(triangle):
    """Boundary of [a,b,c] in the canonical increasing edge basis."""
    a, b, c = triangle
    answer = {}
    for coefficient, edge in ((1, (b,c)), (-1, (a,c)), (1, (a,b))):
        key, sign = oriented_edge(*edge)
        answer[key] = answer.get(key, 0) + coefficient * sign
    return {edge: value for edge, value in answer.items() if value}


def chain_add(*chains):
    answer = {}
    for chain in chains:
        for cell, coefficient in chain.items():
            answer[cell] = answer.get(cell, 0) + coefficient
    return {cell: value for cell, value in answer.items() if value}


def edge_boundary(chain):
    answer = {}
    for (a,b), coefficient in chain.items():
        answer[a] = answer.get(a, 0) - coefficient
        answer[b] = answer.get(b, 0) + coefficient
    return {vertex: value for vertex, value in answer.items() if value}
