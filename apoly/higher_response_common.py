"""Exact higher-response helpers for Works 1889--1896.

The word ``jet`` in this campaign means the displayed finite divided-log
response coordinate.  Nothing here constructs an analytic jet bundle.
"""

from __future__ import annotations

from itertools import product

from finite_cyclotomic_residual_common import (
    ONE,
    PRINCIPAL_EXTENSION_UNITS,
    add,
    elt,
    mul,
    norm,
    p_adic_exp,
    p_adic_exp_base,
    p_adic_log,
    p_adic_log_base,
    trace,
)

M9 = 9
R9 = tuple(product(range(M9), repeat=2))
DIGITS = tuple(product(range(3), repeat=2))


def add9(x, y):
    return ((x[0] + y[0]) % M9, (x[1] + y[1]) % M9)


def mul9(x, y):
    a, b = x
    c, d = y
    return ((a * c - b * d) % M9, (a * d + b * c - b * d) % M9)


def scale9(c: int, x):
    return ((c * x[0]) % M9, (c * x[1]) % M9)


def raw_principal_coordinate(unit):
    """Return r mod 9 from u=1+3r."""
    return (((unit[0] - 1) % 27) // 3, (unit[1] % 27) // 3)


def principal_from_raw(raw):
    return elt(1 + 3 * raw[0], 3 * raw[1])


def divided_log(unit):
    """Return log(u)/3 in R/9."""
    value = p_adic_log(unit)
    if value[0] % 3 or value[1] % 3:
        raise ValueError("p-adic logarithm did not land in 3R")
    return (value[0] // 3, value[1] // 3)


def exp_divided(coordinate):
    return p_adic_exp(elt(3 * coordinate[0], 3 * coordinate[1]))


def divided_log_base(unit: int) -> int:
    value = p_adic_log_base(unit)
    if value % 3:
        raise ValueError("base logarithm did not land in 3A")
    return value // 3


def exp_divided_base(coordinate: int) -> int:
    return p_adic_exp_base(3 * (coordinate % 9))


def digit_pair(coordinate):
    """Low and high base-three digits of an R/9 coordinate."""
    low = (coordinate[0] % 3, coordinate[1] % 3)
    high = (coordinate[0] // 3, coordinate[1] // 3)
    return low, high


def from_digit_pair(low, high):
    return ((low[0] + 3 * high[0]) % 9, (low[1] + 3 * high[1]) % 9)


def digit_add(left, right):
    """Add R/9 coordinates through their two base-three digit cells."""
    (ll, lh), (rl, rh) = digit_pair(left), digit_pair(right)
    total0, total1 = ll[0] + rl[0], ll[1] + rl[1]
    low = (total0 % 3, total1 % 3)
    carry = (total0 // 3, total1 // 3)
    high = ((lh[0] + rh[0] + carry[0]) % 3,
            (lh[1] + rh[1] + carry[1]) % 3)
    return from_digit_pair(low, high), carry


def raw_group_law(left, right):
    """r*s = r+s+3rs for (1+3r)(1+3s), modulo 27."""
    return add9(add9(left, right), scale9(3, mul9(left, right)))


def divided_log_polynomial(raw):
    """r - (3/2)r^2 + 3r^3 modulo 9; 3/2 is 6 mod 9."""
    square = mul9(raw, raw)
    cube = mul9(square, raw)
    return add9(add9(raw, scale9(-6, square)), scale9(3, cube))


def trace9(value):
    return (2 * value[0] - value[1]) % 9


def norm_log_bridge(unit):
    return divided_log_base(norm(unit)), trace9(divided_log(unit))


def fibre_profile(function, domain):
    fibres = {}
    for item in domain:
        fibres.setdefault(function(item), 0)
        fibres[function(item)] += 1
    profile = {}
    for size in fibres.values():
        profile[size] = profile.get(size, 0) + 1
    return {str(size): count for size, count in sorted(profile.items())}


def mixed_difference(r, s, e, f):
    """Mixed finite difference of the raw principal-unit group law."""
    return add9(
        add9(raw_group_law(add9(r, e), add9(s, f)), raw_group_law(r, s)),
        scale9(-1, add9(raw_group_law(add9(r, e), s), raw_group_law(r, add9(s, f)))),
    )


UNITS = tuple(PRINCIPAL_EXTENSION_UNITS)

