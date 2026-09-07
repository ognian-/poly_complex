"""Exact arithmetic for R=(Z/27Z)[z]/(z^2+z+1)."""

from __future__ import annotations

from functools import lru_cache
from itertools import product

MODULUS = 27
ZERO = (0, 0)
ONE = (1, 0)
ZETA = (0, 1)
PI = (1, -1)  # 1-zeta; coordinates are normalized by every operation.
PRINCIPAL_UNITS = tuple(1 + 3 * k for k in range(9))


def elt(a: int, b: int = 0) -> tuple[int, int]:
    return (a % MODULUS, b % MODULUS)


ELEMENTS = tuple(elt(a, b) for a, b in product(range(MODULUS), repeat=2))


def add(x, y):
    return elt(x[0] + y[0], x[1] + y[1])


def neg(x):
    return elt(-x[0], -x[1])


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    a, b = x
    c, d = y
    return elt(a * c - b * d, a * d + b * c - b * d)


def power(x, exponent: int):
    if exponent < 0:
        raise ValueError("negative powers are not defined on all elements")
    out, base = ONE, x
    while exponent:
        if exponent & 1:
            out = mul(out, base)
        base = mul(base, base)
        exponent //= 2
    return out


def conjugate(x):
    a, b = x
    return elt(a - b, -b)


def trace(x) -> int:
    a, b = x
    return (2 * a - b) % MODULUS


def norm(x) -> int:
    a, b = x
    return (a * a - a * b + b * b) % MODULUS


def embed(a: int):
    return elt(a, 0)


def mu3_action(power_of_zeta: int, x):
    return mul(power(ZETA, power_of_zeta % 3), x)


def mu3_orbit(x):
    return tuple(sorted({mu3_action(j, x) for j in range(3)}))


def orbit_product(x):
    out = ONE
    for j in range(3):
        out = mul(out, mu3_action(j, x))
    return out


def v3(value: int) -> int:
    value %= MODULUS
    if value == 0:
        return 3
    depth = 0
    while value % 3 == 0:
        value //= 3
        depth += 1
    return depth


@lru_cache(maxsize=None)
def pi_power_ideal(depth: int) -> frozenset[tuple[int, int]]:
    if not 0 <= depth <= 6:
        raise ValueError("depth must lie between 0 and 6")
    generator = power(elt(*PI), depth)
    return frozenset(mul(generator, x) for x in ELEMENTS)


def pi_valuation(x) -> int:
    """Truncated (1-zeta)-adic depth in R; zero has terminal depth six."""
    return max(depth for depth in range(7) if x in pi_power_ideal(depth))


def is_unit(x) -> bool:
    return pi_valuation(x) == 0


def multiplication_matrix(x):
    a, b = x
    return ((a % MODULUS, (-b) % MODULUS), (b % MODULUS, (a - b) % MODULUS))


def principal_unit_orbit(value: int) -> tuple[int, ...]:
    return tuple(sorted({value * unit % MODULUS for unit in PRINCIPAL_UNITS}))


BASE_SHADOWS = tuple(sorted({principal_unit_orbit(a) for a in range(MODULUS)}))
SOURCE_SHADOWS = tuple(sorted({mu3_orbit(x) for x in ELEMENTS}))


def base_hyperadd(left: tuple[int, ...], right: tuple[int, ...]):
    return frozenset(principal_unit_orbit(a + b) for a in left for b in right)


def base_hypermul(left: tuple[int, ...], right: tuple[int, ...]):
    return principal_unit_orbit(left[0] * right[0])


def source_hyperadd(left, right):
    return frozenset(mu3_orbit(add(x, y)) for x in left for y in right)


def source_hypermul(left, right):
    return mu3_orbit(mul(left[0], right[0]))


def trace_relation(source_shadow):
    return frozenset(principal_unit_orbit(trace(x)) for x in source_shadow)


def norm_shadow(source_shadow):
    values = {principal_unit_orbit(norm(x)) for x in source_shadow}
    if len(values) != 1:
        raise ValueError("norm failed to descend")
    return next(iter(values))


THREE_IDEAL = tuple(elt(3 * a, 3 * b) for a, b in product(range(9), repeat=2))
PRINCIPAL_EXTENSION_UNITS = tuple(add(ONE, value) for value in THREE_IDEAL)
INV2 = pow(2, -1, MODULUS)


def divide_lattice_by_three(value):
    if value[0] % 3 or value[1] % 3:
        raise ValueError("value is not in 3R")
    return elt((value[0] // 3) % 9, (value[1] // 3) % 9)


def p_adic_log(value):
    """Logarithm 1+3R -> 3R, evaluated modulo 27 before division is lost."""
    r = divide_lattice_by_three(sub(value, ONE))
    r2, r3 = mul(r, r), mul(mul(r, r), r)
    return add(
        add(elt(3 * r[0], 3 * r[1]), elt(-9 * INV2 * r2[0], -9 * INV2 * r2[1])),
        elt(9 * r3[0], 9 * r3[1]),
    )


def p_adic_exp(value):
    """Exponential 3R -> 1+3R modulo 27."""
    r = divide_lattice_by_three(value)
    r2, r3 = mul(r, r), mul(mul(r, r), r)
    return add(
        ONE,
        add(
            add(elt(3 * r[0], 3 * r[1]), elt(9 * INV2 * r2[0], 9 * INV2 * r2[1])),
            elt(9 * INV2 * r3[0], 9 * INV2 * r3[1]),
        ),
    )


def p_adic_log_base(value: int) -> int:
    if value % 3 != 1:
        raise ValueError("base value is not a principal unit")
    r = ((value % MODULUS) - 1) // 3
    return (3 * r - 9 * INV2 * r * r + 9 * r * r * r) % MODULUS


def p_adic_exp_base(value: int) -> int:
    if value % 3:
        raise ValueError("base exponential requires a value in 3A")
    r = (value % MODULUS) // 3
    return (1 + 3 * r + 9 * INV2 * r * r + 9 * INV2 * r * r * r) % MODULUS


def principal_inverse(value):
    if value not in PRINCIPAL_EXTENSION_UNITS:
        raise ValueError("only principal units are supported")
    return power(value, 8)


def p_adic_eml(left, right):
    """Typed gate 3R x (1+3R) -> (1+3R)."""
    if left not in THREE_IDEAL or right not in PRINCIPAL_EXTENSION_UNITS:
        raise ValueError("p-adic EML sort violation")
    return sub(p_adic_exp(left), p_adic_log(right))
