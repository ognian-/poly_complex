#!/usr/bin/env python3
"""Exact finite primitives for Works 2218--2258.

Sparse polynomials use rational coefficients and exponent tuples.  The
module intentionally has no third-party dependency: it is a finite witness
laboratory, not an implementation of Lamy's infinite complexes.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from typing import Iterable, Mapping, Sequence

Monomial = tuple[int, ...]
Polynomial = dict[Monomial, Fraction]
PolynomialMap = tuple[Polynomial, ...]


def _clean(p: Mapping[Monomial, Fraction | int]) -> Polynomial:
    return {m: Fraction(c) for m, c in p.items() if Fraction(c)}


def constant(n: int, value: Fraction | int) -> Polynomial:
    return _clean({(0,) * n: Fraction(value)})


def variables(n: int) -> PolynomialMap:
    return tuple({tuple(1 if i == j else 0 for i in range(n)): Fraction(1)}
                 for j in range(n))


def add(*polynomials: Mapping[Monomial, Fraction | int]) -> Polynomial:
    out: Polynomial = {}
    for p in polynomials:
        for m, c in p.items():
            out[m] = out.get(m, Fraction(0)) + Fraction(c)
    return _clean(out)


def scale(c: Fraction | int, p: Mapping[Monomial, Fraction | int]) -> Polynomial:
    return _clean({m: Fraction(c) * Fraction(a) for m, a in p.items()})


def mul(p: Mapping[Monomial, Fraction | int],
        q: Mapping[Monomial, Fraction | int]) -> Polynomial:
    out: Polynomial = {}
    for a, ca in p.items():
        for b, cb in q.items():
            m = tuple(x + y for x, y in zip(a, b))
            out[m] = out.get(m, Fraction(0)) + Fraction(ca) * Fraction(cb)
    return _clean(out)


def power(p: Mapping[Monomial, Fraction | int], exponent: int) -> Polynomial:
    if exponent < 0:
        raise ValueError("the finite polynomial laboratory has no localization")
    n = len(next(iter(p), ()))
    out = constant(n, 1)
    base = _clean(p)
    k = exponent
    while k:
        if k & 1:
            out = mul(out, base)
        base = mul(base, base)
        k //= 2
    return out


def substitute(p: Mapping[Monomial, Fraction | int],
               inputs: Sequence[Mapping[Monomial, Fraction | int]]) -> Polynomial:
    n = len(inputs)
    out = constant(n, 0)
    for exponents, coefficient in p.items():
        term = constant(n, coefficient)
        for source, exponent in zip(inputs, exponents):
            term = mul(term, power(source, exponent))
        out = add(out, term)
    return out


def compose(outer: Sequence[Mapping[Monomial, Fraction | int]],
            inner: Sequence[Mapping[Monomial, Fraction | int]]) -> PolynomialMap:
    """Return outer after inner."""
    return tuple(substitute(p, inner) for p in outer)


def degree(p: Mapping[Monomial, Fraction | int]) -> int:
    return max((sum(m) for m, c in p.items() if c), default=-1)


def degree_tuple(mapping: Sequence[Mapping[Monomial, Fraction | int]]) -> tuple[int, ...]:
    return tuple(sorted((degree(p) for p in mapping), reverse=True))


def polynomial_key(p: Mapping[Monomial, Fraction | int]):
    return tuple(sorted(((m, Fraction(c).numerator, Fraction(c).denominator)
                         for m, c in p.items() if c)))


def map_key(mapping: Sequence[Mapping[Monomial, Fraction | int]]):
    return tuple(polynomial_key(p) for p in mapping)


def _monomial_order(m: Monomial):
    return (sum(m), m)


def span_basis(polynomials: Iterable[Mapping[Monomial, Fraction | int]]):
    """Canonical RREF basis of a finite rational polynomial span."""
    rows = [_clean(p) for p in polynomials if _clean(p)]
    columns = sorted({m for p in rows for m in p}, key=_monomial_order, reverse=True)
    matrix = [[p.get(m, Fraction(0)) for m in columns] for p in rows]
    pivot_row = 0
    for col in range(len(columns)):
        pivot = next((r for r in range(pivot_row, len(matrix)) if matrix[r][col]), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        lead = matrix[pivot_row][col]
        matrix[pivot_row] = [x / lead for x in matrix[pivot_row]]
        for r in range(len(matrix)):
            if r != pivot_row and matrix[r][col]:
                factor = matrix[r][col]
                matrix[r] = [x - factor * y
                             for x, y in zip(matrix[r], matrix[pivot_row])]
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    basis = []
    for row in matrix:
        p = _clean({m: c for m, c in zip(columns, row)})
        if p:
            basis.append(p)
    basis.sort(key=lambda p: next(_monomial_order(m) for m in columns if p.get(m)),
               reverse=True)
    return tuple(polynomial_key(p) for p in basis)


def affine_class(functions: Sequence[Mapping[Monomial, Fraction | int]]):
    n = len(next(iter(functions[0]))) if functions else 1
    return span_basis((constant(n, 1), *functions))


def span_contains(big: Sequence[Mapping[Monomial, Fraction | int]],
                  small: Sequence[Mapping[Monomial, Fraction | int]]) -> bool:
    return span_basis(big) == span_basis((*big, *small))


def weighted_degree(p: Mapping[Monomial, Fraction | int],
                    weights: Sequence[Fraction | int]):
    if not p:
        return None
    return max(sum(Fraction(a) * exponent for a, exponent in zip(weights, m))
               for m in p)


def valuation(p: Mapping[Monomial, Fraction | int],
              weights: Sequence[Fraction | int]):
    value = weighted_degree(p, weights)
    return None if value is None else -value


def leading_support(p: Mapping[Monomial, Fraction | int],
                    weights: Sequence[Fraction | int]):
    top = weighted_degree(p, weights)
    return tuple(sorted(m for m in p
                        if sum(Fraction(a) * e for a, e in zip(weights, m)) == top))


def newton_support(p: Mapping[Monomial, Fraction | int]):
    return tuple(sorted(m for m, c in p.items() if c))


def normalize_log_weights(beta: Sequence[Fraction | int]):
    values = tuple(Fraction(x) for x in beta)
    mean = sum(values, Fraction(0)) / len(values)
    return tuple(x - mean for x in values)


def squared_distance(beta: Sequence[Fraction | int],
                     gamma: Sequence[Fraction | int]):
    b, g = normalize_log_weights(beta), normalize_log_weights(gamma)
    return sum((x - y) ** 2 for x, y in zip(b, g))


def chamber_permutations(beta: Sequence[Fraction | int]):
    values = tuple(Fraction(x) for x in beta)
    return tuple(tuple(values[i] for i in p) for p in permutations(range(len(values))))


def clipped_ratio_log(value: Fraction | int, threshold: Fraction | int = 1):
    return min(Fraction(value), Fraction(threshold))


def excess_ratio_log(value: Fraction | int, threshold: Fraction | int = 1):
    return max(Fraction(0), Fraction(value) - Fraction(threshold))


def clip_excess_vector(beta: Sequence[Fraction | int], base: int = -1,
                       threshold: Fraction | int = 1):
    values = tuple(Fraction(x) for x in beta)
    b = values[base]
    ratios = tuple(x - b for i, x in enumerate(values) if i != base % len(values))
    clipped = tuple(clipped_ratio_log(x, threshold) for x in ratios)
    excess = tuple(excess_ratio_log(x, threshold) for x in ratios)
    return ratios, clipped, excess


def reconstruct_ratios(clipped: Sequence[Fraction | int],
                       excess: Sequence[Fraction | int]):
    return tuple(Fraction(x) + Fraction(e) for x, e in zip(clipped, excess))


def permute_polynomial(p: Mapping[Monomial, Fraction | int], permutation: Sequence[int]):
    return _clean({tuple(m[i] for i in permutation): c for m, c in p.items()})


def elementary_map(n: int, target: int,
                   increment: Mapping[Monomial, Fraction | int]) -> PolynomialMap:
    xs = list(variables(n))
    xs[target] = add(xs[target], increment)
    return tuple(xs)


def inverse_elementary_map(n: int, target: int,
                           increment: Mapping[Monomial, Fraction | int]) -> PolynomialMap:
    xs = list(variables(n))
    xs[target] = add(xs[target], scale(-1, increment))
    return tuple(xs)

