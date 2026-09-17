#!/usr/bin/env python3
"""Small exact Q[s] and Q(s) toolkit for Theory 174.

No external CAS is used.  Polynomials are immutable coefficient tuples in
ascending degree.  The implementation is intentionally narrow but exact.
"""
from __future__ import annotations

from fractions import Fraction as Q
from functools import reduce
from math import gcd, isqrt, lcm


ZERO = (Q(0),)
ONE = (Q(1),)
X = (Q(0), Q(1))


def poly(value=0):
    if isinstance(value, tuple):
        return trim(tuple(Q(x) for x in value))
    if isinstance(value, list):
        return trim(tuple(Q(x) for x in value))
    return (Q(value),)


def trim(value):
    value = tuple(Q(x) for x in value)
    end = len(value)
    while end > 1 and not value[end - 1]:
        end -= 1
    return value[:end] or ZERO


def pzero(value):
    return len(value) == 1 and not value[0]


def padd(*values):
    if not values:
        return ZERO
    size = max(len(value) for value in values)
    return trim(tuple(sum(((value[i] if i < len(value) else Q(0)) for value in values), Q(0)) for i in range(size)))


def pneg(value):
    return tuple(-x for x in value)


def psub(left, right):
    return padd(left, pneg(right))


def pmul(left, right):
    if pzero(left) or pzero(right):
        return ZERO
    out = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(tuple(out))


def pscale(value, item):
    value = Q(value)
    return trim(tuple(value * x for x in item)) if value else ZERO


def ppow(value, exponent):
    out, base = ONE, value
    while exponent:
        if exponent & 1:
            out = pmul(out, base)
        base = pmul(base, base)
        exponent //= 2
    return out


def peval(value, point):
    point = Q(point)
    out = Q(0)
    for coefficient in reversed(value):
        out = out * point + coefficient
    return out


def pdivmod(numerator, denominator):
    numerator, denominator = trim(numerator), trim(denominator)
    if pzero(denominator):
        raise ZeroDivisionError
    if len(numerator) < len(denominator):
        return ZERO, numerator
    quotient = [Q(0)] * (len(numerator) - len(denominator) + 1)
    remainder = numerator
    while not pzero(remainder) and len(remainder) >= len(denominator):
        shift = len(remainder) - len(denominator)
        coefficient = remainder[-1] / denominator[-1]
        quotient[shift] += coefficient
        subtract = (Q(0),) * shift + tuple(coefficient * x for x in denominator)
        remainder = psub(remainder, subtract)
    return trim(tuple(quotient)), trim(remainder)


def pexact_div(numerator, denominator):
    quotient, remainder = pdivmod(numerator, denominator)
    if not pzero(remainder):
        raise ValueError("polynomial division is not exact")
    return quotient


def pmonic(value):
    value = trim(value)
    return value if pzero(value) else pscale(1 / value[-1], value)


def pgcd(left, right):
    left, right = trim(left), trim(right)
    while not pzero(right):
        _, remainder = pdivmod(left, right)
        left, right = right, remainder
    return pmonic(left)


def pgcd_many(values):
    values = [value for value in values if not pzero(value)]
    return reduce(pgcd, values) if values else ZERO


def pderivative(value):
    return trim(tuple(Q(i) * value[i] for i in range(1, len(value)))) if len(value) > 1 else ZERO


def psquarefree(value):
    value = pmonic(value)
    common = pgcd(value, pderivative(value))
    return pexact_div(value, common) if len(common) > 1 else value


def divisors(value):
    value = abs(int(value))
    if value == 0:
        return [0]
    out = set()
    for item in range(1, isqrt(value) + 1):
        if value % item == 0:
            out.update((item, value // item))
    return sorted(out)


def integer_coefficients(value):
    denominator = lcm(*(x.denominator for x in value))
    integers = [int(x * denominator) for x in value]
    common = reduce(gcd, (abs(x) for x in integers if x), 0) or 1
    integers = [x // common for x in integers]
    if integers[-1] < 0:
        integers = [-x for x in integers]
    return integers


def rational_roots(value):
    """Return every rational root by the rational-root theorem."""
    value = trim(value)
    if len(value) <= 1:
        return []
    roots = set()
    work = value
    while len(work) > 1 and not work[0]:
        roots.add(Q(0))
        work = work[1:]
    integers = integer_coefficients(work)
    if not integers[0]:
        raise AssertionError("zero constant survived")
    for numerator in divisors(integers[0]):
        for denominator in divisors(integers[-1]):
            if denominator == 0:
                continue
            for sign in (-1, 1):
                root = Q(sign * numerator, denominator)
                if peval(work, root) == 0:
                    roots.add(root)
    return sorted(roots)


def pfactor_rational(value):
    """Exact linear rational factors plus a recorded residual factor."""
    work = pmonic(value)
    factors = []
    for root in rational_roots(work):
        factor = (-root, Q(1))
        multiplicity = 0
        while len(work) > 1:
            quotient, remainder = pdivmod(work, factor)
            if not pzero(remainder):
                break
            work = quotient
            multiplicity += 1
        if multiplicity:
            factors.append({"root": qstr(root), "multiplicity": multiplicity, "factor": pstr(factor)})
    if len(work) > 1:
        factors.append({"root": None, "multiplicity": 1, "factor": pstr(pmonic(work))})
    return factors


def qstr(value):
    value = Q(value)
    return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def pstr(value, variable="s"):
    value = trim(value)
    if pzero(value):
        return "0"
    terms = []
    for power in range(len(value) - 1, -1, -1):
        coefficient = value[power]
        if not coefficient:
            continue
        sign = "-" if coefficient < 0 else "+"
        absolute = abs(coefficient)
        if power == 0:
            atom = str(qstr(absolute))
        else:
            coeff = "" if absolute == 1 else f"{qstr(absolute)}*"
            atom = coeff + variable + (f"^{power}" if power > 1 else "")
        terms.append((sign, atom))
    first_sign, first_atom = terms[0]
    out = ("-" if first_sign == "-" else "") + first_atom
    for sign, atom in terms[1:]:
        out += sign + atom
    return out


class Rat:
    """Reduced rational function over Q[s]."""
    __slots__ = ("numerator", "denominator")

    def __init__(self, numerator=ZERO, denominator=ONE):
        numerator, denominator = trim(poly(numerator)), trim(poly(denominator))
        if pzero(denominator):
            raise ZeroDivisionError
        if pzero(numerator):
            self.numerator, self.denominator = ZERO, ONE
            return
        common = pgcd(numerator, denominator)
        numerator, denominator = pexact_div(numerator, common), pexact_div(denominator, common)
        if denominator[-1] < 0:
            numerator, denominator = pneg(numerator), pneg(denominator)
        self.numerator, self.denominator = numerator, denominator

    def __bool__(self):
        return not pzero(self.numerator)

    def __neg__(self):
        return Rat(pneg(self.numerator), self.denominator)

    def __add__(self, other):
        other = other if isinstance(other, Rat) else Rat(poly(other))
        return Rat(padd(pmul(self.numerator, other.denominator), pmul(other.numerator, self.denominator)), pmul(self.denominator, other.denominator))

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other if isinstance(other, Rat) else -Rat(poly(other)))

    def __rsub__(self, other):
        return Rat(poly(other)) - self

    def __mul__(self, other):
        other = other if isinstance(other, Rat) else Rat(poly(other))
        return Rat(pmul(self.numerator, other.numerator), pmul(self.denominator, other.denominator))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = other if isinstance(other, Rat) else Rat(poly(other))
        if not other:
            raise ZeroDivisionError
        return Rat(pmul(self.numerator, other.denominator), pmul(self.denominator, other.numerator))

    def __rtruediv__(self, other):
        return Rat(poly(other)) / self

    def __eq__(self, other):
        other = other if isinstance(other, Rat) else Rat(poly(other))
        return self.numerator == other.numerator and self.denominator == other.denominator

    def __hash__(self):
        return hash((self.numerator, self.denominator))

    def evaluate(self, point):
        denominator = peval(self.denominator, point)
        if not denominator:
            raise ZeroDivisionError
        return peval(self.numerator, point) / denominator

    def __repr__(self):
        return rstr(self)


def rstr(value, variable="s"):
    if value.denominator == ONE:
        return pstr(value.numerator, variable)
    return f"({pstr(value.numerator, variable)})/({pstr(value.denominator, variable)})"


__all__ = [
    "Q", "ZERO", "ONE", "X", "Rat", "poly", "trim", "pzero", "padd", "pneg",
    "psub", "pmul", "pscale", "ppow", "peval", "pdivmod", "pexact_div", "pmonic",
    "pgcd", "pgcd_many", "pderivative", "psquarefree", "rational_roots", "pfactor_rational",
    "qstr", "pstr", "rstr",
]
