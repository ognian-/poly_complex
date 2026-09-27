"""Exact finite companions, not execution of the Theory285 native category."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "4363af2c3b90c30877ca7ac03c3569b37d6d3961"


def degree_guard(n):
    if type(n) is not int or not 0 <= n <= 12:
        raise ValueError("literal integer degree in 0..12 required")
    return n


@dataclass(frozen=True)
class Quad:
    """Q[omega]/(omega^2-omega+4), independently implemented here."""

    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Quad) else Quad(F(x))

    def __add__(self, other):
        other = self.coerce(other)
        return Quad(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        other = self.coerce(other)
        return Quad(self.a * other.a - 4 * self.b * other.b,
                    self.a * other.b + self.b * other.a + self.b * other.b)

    __rmul__ = __mul__

    def conjugate(self):
        return Quad(self.a + self.b, -self.b)

    def inverse(self):
        norm = self.a * self.a + self.a * self.b + 4 * self.b * self.b
        if not norm:
            raise ZeroDivisionError("zero quadratic coefficient")
        z = self.conjugate()
        return Quad(z.a / norm, z.b / norm)

    def __truediv__(self, other):
        return self * self.coerce(other).inverse()

    def __pow__(self, n):
        if type(n) is not int:
            raise ValueError("literal integer exponent required")
        if n < 0:
            return self.inverse() ** (-n)
        answer, x = Quad(1), self
        while n:
            if n & 1:
                answer *= x
            x *= x
            n //= 2
        return answer


def ident(n, one=F(1)):
    return tuple(tuple(one if i == j else 0 * one for j in range(n)) for i in range(n))


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def scale(c, a):
    return tuple(tuple(c * x for x in row) for row in a)


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def comm(a, b):
    return sub(mul(a, b), mul(b, a))


def block_diag(a):
    n = len(a)
    return tuple(tuple(a[i % n][j % n] if i // n == j // n else F(0)
                       for j in range(2 * n)) for i in range(2 * n))


def average(x, omega):
    one = ident(len(x))
    d = sub(scale(2, omega), one)
    # (2 omega - 1)^2 = -15, so this is exact rational inversion.
    return mul(sub(add(mul(omega, x), mul(x, omega)), x), scale(F(-1, 15), d))


def v2(x):
    x = F(x)
    if not x:
        raise ValueError("zero has no finite valuation")
    n, d, value = abs(x.numerator), x.denominator, 0
    while n % 2 == 0:
        n //= 2
        value += 1
    while d % 2 == 0:
        d //= 2
        value -= 1
    return value


def unit_root(bits):
    if type(bits) is not int or not 3 <= bits <= 512:
        raise ValueError("literal precision in 3..512 required")
    r = 1
    for n in range(1, bits):
        if (r * r - r + 4) % (2 ** (n + 1)):
            r += 2 ** n
    assert (r * r - r + 4) % (2 ** bits) == 0
    return r


def series_checks(degree=12):
    degree_guard(degree)
    omega, one = Quad(0, 1), Quad(1)
    pi = one - omega
    gs = [pi ** (-n * n) for n in range(degree + 1)]
    inverse = [one]
    for n in range(1, degree + 1):
        inverse.append(-sum((gs[i] * inverse[n - i] for i in range(1, n + 1)), Quad()))
    for n, q in enumerate(gs):
        s = omega ** (-n * n)
        assert q.conjugate() == s
        assert Quad(q.a) + omega * Quad(q.b) == q
        assert Quad(q.a) + pi * Quad(q.b) == s
        assert all(f.denominator & (f.denominator - 1) == 0 for f in (q.a, q.b))
        root = unit_root(2 * n * n + 32)
        assert v2(q.a + q.b * root) == -2 * n * n
        assert v2(s.a + s.b * root) == 0
        assert sum((gs[i] * inverse[n - i] for i in range(n + 1)), Quad()) == (one if n == 0 else Quad())
    return {"coefficients": len(gs), "formal_inverse_coefficients": len(inverse),
            "maximum_root_precision": 2 * degree * degree + 32}


def cochain_matrix_checks():
    q0, q1, omega = Quad(), Quad(1), Quad(0, 1)
    pi, d = q1 - omega, 2 * omega - q1
    a = ((q0, Quad(-4)), (q1, q1))
    one = ident(2, q1)
    p = scale(d.inverse(), sub(a, scale(pi, one)))
    other = sub(one, p)
    row = ((q1, omega),)
    column = (((omega - q1) / d,), (q1 / d,))
    assert mul(column, row) == p
    assert mul(row, column) == ((q1,),)
    assert mul(a, column) == scale(omega, column)
    assert mul(row, a) == scale(omega, row)
    assert mul(p, p) == p and mul(other, other) == other
    assert mul(p, other) == scale(q0, one)
    assert mul(row, other) == scale(q0, row)
    count = 0
    for n in range(13):
        g = pi ** (-n * n)
        m = ((Quad(g.a), Quad(-4 * g.b)), (Quad(g.b), Quad(g.a + g.b)))
        rational = scale(-1, m)
        integral_two = scale(-g.conjugate(), other)
        assert sub(integral_two, rational) == scale(g, p)
        assert mul(row, integral_two) == scale(q0, row)
        assert mul(rational, column) == scale(-g, column)
        count += 1
    return {"native_primitive_matrix_companions": count, "projector_checks": 8}


def graded_matrix_checks():
    a2 = ((F(0), F(-4)), (F(1), F(1)))
    s2 = ((F(1), F(1)), (F(0), F(-1)))
    assert mul(s2, s2) == ident(2)
    assert average(s2, a2) == scale(0, s2)
    omega, one = block_diag(a2), ident(4)
    pi, d = sub(one, omega), sub(scale(2, omega), one)
    noncommuting, count = 0, 0
    for seed in range(1, 33):
        f = tuple(tuple(F(((seed + 3) * (i + 1) * (j + 2) + i * i + seed * j * j) % 9 - 4)
                        for j in range(4)) for i in range(4))
        g = mul(f, f)  # Independently ensures [f,g]=0.
        assert comm(f, g) == scale(0, one)
        aa, bb = average(f, omega), average(g, omega)
        u, v = sub(f, aa), sub(g, bb)
        assert average(aa, omega) == aa
        assert comm(aa, omega) == scale(0, one)
        assert mul(omega, u) == mul(u, pi)
        assert mul(omega, v) == mul(v, pi)
        assert add(comm(aa, bb), comm(u, v)) == scale(0, one)
        left = comm(add(aa, mul(omega, bb)), add(aa, mul(pi, bb)))
        right = mul(d, comm(u, v))
        assert left == right
        noncommuting += int(comm(aa, bb) != scale(0, one))
        count += 1
    assert noncommuting > 0
    return {"commuting_input_matrix_pairs": count,
            "noncommuting_averaged_control_pairs": noncommuting,
            "averaging_an_invertible_matrix_to_zero": True}


def run():
    rejected = 0
    for bad in [True, False, -1, 13, 1.0, "3", None, [], {}]:
        try:
            degree_guard(bad)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("malformed degree accepted")
    for bad in [True, 2, 513, 32.0]:
        try:
            unit_root(bad)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("malformed precision accepted")
    return {
        "schema": "Theory285-solid-companion-v1", "baseline": BASELINE,
        "automatic_promotions": 0, "authority": "finite exact algebra companion only",
        "pins": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                 for name in ["theory285-solid-design.json", "theory285-solid.md",
                              "apoly/theory285_solid.py"]},
        "series": series_checks(), "cochain_matrices": cochain_matrix_checks(),
        "graded_matrices": graded_matrix_checks(), "malformed_rejections": rejected,
        "independent_mathematical_families": 1, "native_category_executed": False,
        "transcendence_or_infinite_series_computed": False,
        "claims_not_implied": ["I1 squared nonzero", "I idempotent", "I nonnilpotent",
                               "all averaged native units are nonunits"],
        "passed": True,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
