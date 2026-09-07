"""Exact finite helpers for Works 1825--1866.

The independent reconstruction at Work 1865 must not import this module.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import product
from typing import Iterable

Q = Fraction


def clean_poly(poly: dict[int, int | Fraction]) -> dict[int, Fraction]:
    return {int(k): Q(v) for k, v in poly.items() if v}


def add_poly(left, right):
    out = defaultdict(Q)
    for exponent, coefficient in clean_poly(left).items():
        out[exponent] += coefficient
    for exponent, coefficient in clean_poly(right).items():
        out[exponent] += coefficient
    return clean_poly(out)


def scale_poly(poly, scalar):
    return clean_poly({exponent: Q(scalar) * coefficient
                       for exponent, coefficient in clean_poly(poly).items()})


def mul_poly(left, right):
    out = defaultdict(Q)
    for i, a in clean_poly(left).items():
        for j, b in clean_poly(right).items():
            out[i + j] += a * b
    return clean_poly(out)


def frobenius_exponents(poly, p: int):
    return clean_poly({p * exponent: coefficient
                       for exponent, coefficient in clean_poly(poly).items()})


def tau(poly, p: int):
    """Normalized Frobenius trace on finite Laurent polynomials."""
    return clean_poly({exponent // p: coefficient
                       for exponent, coefficient in clean_poly(poly).items()
                       if exponent % p == 0})


def tau_iter(poly, p: int, depth: int):
    out = clean_poly(poly)
    for _ in range(depth):
        out = tau(out, p)
    return out


def derivative_q(poly):
    """The Euler derivation q d/dq."""
    return clean_poly({exponent: exponent * coefficient
                       for exponent, coefficient in clean_poly(poly).items()})


def poly_tuple(poly):
    return tuple((exponent, int(coefficient) if coefficient.denominator == 1
                  else (coefficient.numerator, coefficient.denominator))
                 for exponent, coefficient in sorted(clean_poly(poly).items()))


def finite_polynomials(exponents: Iterable[int], coefficients=(-1, 0, 1)):
    exponents = tuple(exponents)
    for values in product(coefficients, repeat=len(exponents)):
        yield clean_poly(dict(zip(exponents, values)))


def cyclic_convolution(left: tuple[int, ...], right: tuple[int, ...], modulus: int | None = None):
    if len(left) != len(right):
        raise ValueError("cyclic vectors must have equal length")
    n = len(left)
    out = [0] * n
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[(i + j) % n] += a * b
    if modulus is not None:
        out = [value % modulus for value in out]
    return tuple(out)


def rotate(vector: tuple[int, ...], amount: int = 1):
    n = len(vector)
    return tuple(vector[(i - amount) % n] for i in range(n))


def orbit_product(vector: tuple[int, ...]):
    out = (1,) + (0,) * (len(vector) - 1)
    for amount in range(len(vector)):
        out = cyclic_convolution(out, rotate(vector, amount))
    return out


def loop_transfer(index: int, point: int, degree: int):
    """Finite label shadow of Schlichtkrull's free-loop transfer."""
    if index % degree:
        return ()
    return tuple((index, (point + lift) % degree) for lift in range(degree))


def quadratic_mul(x, y, d: int):
    """Multiplication in A[t]/(t^2-d), in the basis (1,t)."""
    a, b = x
    c, e = y
    return (a * c + d * b * e, a * e + b * c)


def quadratic_trace(x):
    return 2 * x[0]


def quadratic_norm(x, d: int):
    a, b = x
    return a * a - d * b * b


def cyclotomic3_mul(x, y, modulus: int):
    """Multiplication in (Z/mod)[z]/(z^2+z+1)."""
    a, b = x
    c, d = y
    return ((a * c - b * d) % modulus,
            (a * d + b * c - b * d) % modulus)


def cyclotomic3_trace(x, modulus: int):
    return (2 * x[0] - x[1]) % modulus


def cyclotomic3_norm(x, modulus: int):
    a, b = x
    return (a * a - a * b + b * b) % modulus


def mu3_orbit(x, modulus: int):
    zeta = (0, 1)
    out = []
    current = x
    for _ in range(3):
        out.append(current)
        current = cyclotomic3_mul(current, zeta, modulus)
    return tuple(sorted(set(out)))


def principal_unit_orbit(value: int, p: int, precision: int):
    modulus = p ** precision
    units = tuple(x for x in range(modulus) if x % p == 1)
    return tuple(sorted({(value * unit) % modulus for unit in units}))


# Exact Q(zeta_3) helpers, with zeta_3^2 + zeta_3 + 1 = 0.
def z3_add(x, y):
    return (Q(x[0]) + Q(y[0]), Q(x[1]) + Q(y[1]))


def z3_mul(x, y):
    a, b = map(Q, x)
    c, d = map(Q, y)
    return (a * c - b * d, a * d + b * c - b * d)


def z3_pow(exponent: int):
    return ((Q(1), Q(0)), (Q(0), Q(1)), (Q(-1), Q(-1)))[exponent % 3]


def z3_poly_mul(left, right):
    out = defaultdict(lambda: (Q(0), Q(0)))
    for i, a in left.items():
        for j, b in right.items():
            out[i + j] = z3_add(out[i + j], z3_mul(a, b))
    return {i: value for i, value in out.items() if value != (0, 0)}


def z3_rotate_q(poly, amount: int):
    return {i: z3_mul(value, z3_pow(amount * i)) for i, value in poly.items()}


def z3_orbit_norm_poly(poly):
    out = {0: (Q(1), Q(0))}
    for amount in range(3):
        out = z3_poly_mul(out, z3_rotate_q(poly, amount))
    return out


def z3_poly_tuple(poly):
    def scalar(value):
        return int(value) if value.denominator == 1 else (value.numerator, value.denominator)
    return tuple((i, scalar(a), scalar(b)) for i, (a, b) in sorted(poly.items()))


def z3_poly_add(left, right):
    out = defaultdict(lambda: (Q(0), Q(0)))
    for i, value in left.items():
        out[i] = z3_add(out[i], value)
    for i, value in right.items():
        out[i] = z3_add(out[i], value)
    return {i: value for i, value in out.items() if value != (0, 0)}


def z3_poly_scale(poly, scalar):
    scalar = (Q(scalar), Q(0))
    return {i: z3_mul(value, scalar) for i, value in poly.items()
            if z3_mul(value, scalar) != (0, 0)}


def z3_poly_derivative_q(poly):
    return {i: (Q(i) * value[0], Q(i) * value[1])
            for i, value in poly.items() if i and value != (0, 0)}
