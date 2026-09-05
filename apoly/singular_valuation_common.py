"""Small dependency-free DVR helpers for the singular oriented-grove works."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations


@dataclass(frozen=True, slots=True)
class Poly:
    """A univariate QQ-polynomial, coefficients stored from low to high."""

    coefficients: tuple[Fraction, ...]

    def __init__(self, coefficients=(0,)):
        values = [Fraction(value) for value in coefficients]
        while len(values) > 1 and values[-1] == 0:
            values.pop()
        object.__setattr__(self, "coefficients", tuple(values))

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Poly) else Poly((value,))

    def __add__(self, other):
        other = self.coerce(other)
        length = max(len(self.coefficients), len(other.coefficients))
        return Poly(tuple(
            (self.coefficients[i] if i < len(self.coefficients) else 0)
            + (other.coefficients[i] if i < len(other.coefficients) else 0)
            for i in range(length)
        ))

    __radd__ = __add__

    def __neg__(self):
        return Poly(tuple(-value for value in self.coefficients))

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) - self

    def __mul__(self, other):
        other = self.coerce(other)
        values = [Fraction(0) for _ in range(len(self.coefficients) + len(other.coefficients) - 1)]
        for i, left in enumerate(self.coefficients):
            for j, right in enumerate(other.coefficients):
                values[i + j] += left * right
        return Poly(tuple(values))

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if exponent < 0:
            raise ValueError("polynomial exponent must be nonnegative")
        answer = Poly((1,))
        base = self
        power = exponent
        while power:
            if power & 1:
                answer *= base
            base *= base
            power //= 2
        return answer

    def __bool__(self):
        return any(self.coefficients)

    def __eq__(self, other):
        return self.coefficients == self.coerce(other).coefficients

    def valuation(self):
        return next((index for index, value in enumerate(self.coefficients) if value), None)

    def shift_down(self, order):
        if any(self.coefficients[:order]):
            raise ValueError("polynomial is not divisible by requested power")
        return Poly(self.coefficients[order:] or (0,))

    def special(self):
        return self.coefficients[0]

    def __str__(self):
        if not self:
            return "0"
        terms = []
        for power in range(len(self.coefficients) - 1, -1, -1):
            coefficient = self.coefficients[power]
            if not coefficient:
                continue
            magnitude = abs(coefficient)
            if power == 0:
                body = str(magnitude)
            elif power == 1:
                body = "t" if magnitude == 1 else f"{magnitude}*t"
            else:
                body = f"t^{power}" if magnitude == 1 else f"{magnitude}*t^{power}"
            if not terms:
                terms.append(("-" if coefficient < 0 else "") + body)
            else:
                terms.append((" - " if coefficient < 0 else " + ") + body)
        return "".join(terms)


t = Poly((0, 1))


def valuation(value):
    return Poly.coerce(value).valuation()


def determinant(rows):
    if not rows:
        return Poly((1,))
    size = len(rows)
    if any(len(row) != size for row in rows):
        raise ValueError("determinant requires a square matrix")
    if size == 1:
        return Poly.coerce(rows[0][0])
    answer = Poly((0,))
    for column, value in enumerate(rows[0]):
        minor = tuple(tuple(row[j] for j in range(size) if j != column)
                      for row in rows[1:])
        answer += (-1 if column % 2 else 1) * Poly.coerce(value) * determinant(minor)
    return answer


def permutation_sign(sequence):
    inversions = sum(sequence[i] > sequence[j]
                     for i in range(len(sequence))
                     for j in range(i + 1, len(sequence)))
    return -1 if inversions % 2 else 1


def bordered_packet(interior, coupling, boundary):
    """Ordered fraction-free boundary packet over QQ[t]."""
    interior = tuple(tuple(Poly.coerce(value) for value in row) for row in interior)
    coupling = tuple(tuple(Poly.coerce(value) for value in row) for row in coupling)
    boundary = tuple(tuple(Poly.coerce(value) for value in row) for row in boundary)
    m = len(interior)
    n = len(boundary)
    answer = []
    for chosen in combinations(range(2 * n), n):
        potentials = tuple(index for index in chosen if index < n)
        currents = tuple(index - n for index in chosen if index >= n)
        missing = tuple(index for index in range(n) if index not in potentials)
        rows = []
        for i in range(m):
            rows.append(tuple(interior[i])
                        + tuple(coupling[i][q] for q in currents))
        for p in missing:
            rows.append(tuple(coupling[i][p] for i in range(m))
                        + tuple(boundary[p][q] for q in currents))
        answer.append((chosen, permutation_sign(potentials + missing) * determinant(rows)))
    return tuple(answer)


def primitive_packet(packet):
    finite = tuple(valuation(value) for _, value in packet if value)
    if not finite:
        return None, tuple(packet)
    delta = min(finite)
    return delta, tuple((key, Poly.coerce(value).shift_down(delta))
                        for key, value in packet)


def specialize_packet(packet):
    return tuple((key, Poly.coerce(value).special()) for key, value in packet)


def nonzero(packet):
    return any(value != 0 for _, value in packet)


def packet_strings(packet):
    return tuple((key, str(value)) for key, value in packet)


def gr24_relation(packet):
    coordinates = dict(packet)
    return (
        coordinates[(0, 1)] * coordinates[(2, 3)]
        - coordinates[(0, 2)] * coordinates[(1, 3)]
        + coordinates[(0, 3)] * coordinates[(1, 2)]
    )


def gr24_tropical_terms(packet):
    coordinates = dict(packet)
    products = (
        coordinates[(0, 1)] * coordinates[(2, 3)],
        coordinates[(0, 2)] * coordinates[(1, 3)],
        coordinates[(0, 3)] * coordinates[(1, 2)],
    )
    values = tuple(valuation(value) for value in products)
    finite = tuple(value for value in values if value is not None)
    minimum = min(finite) if finite else None
    return values, sum(value == minimum for value in finite)
