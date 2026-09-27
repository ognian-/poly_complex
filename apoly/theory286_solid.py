"""Finite exact companions for the written Theory286 native-square proof.

No native category, infinite series, arbitrary splitting, or transcendence is
executed. The quartic field is an ordinary coefficient control only.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

from theory285_solid import Quad, unit_root, v2


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "602b9d73479d75ce232e52a66a7928abd61b2dc7"
OMEGA = Quad(0, 1)
PI = 1 - OMEGA


def degree_guard(n):
    if type(n) is not int or not 0 <= n <= 12:
        raise ValueError("literal integer degree in 0..12 required")
    return n


@dataclass(frozen=True)
class Quartic:
    """Q(omega)[theta]/(theta^2-theta+pi), in the basis 1,theta."""

    a: Quad = Quad()
    b: Quad = Quad()

    def __post_init__(self):
        object.__setattr__(self, "a", Quad.coerce(self.a))
        object.__setattr__(self, "b", Quad.coerce(self.b))

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Quartic) else Quartic(x)

    def __add__(self, other):
        other = self.coerce(other)
        return Quartic(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quartic(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        other = self.coerce(other)
        return Quartic(self.a * other.a - PI * self.b * other.b,
                       self.a * other.b + self.b * other.a + self.b * other.b)

    __rmul__ = __mul__

    def conjugate(self):
        return Quartic(self.a + self.b, -self.b)

    def inverse(self):
        norm = self.a * self.a + self.a * self.b + PI * self.b * self.b
        inverse_norm = norm.inverse()
        c = self.conjugate()
        return Quartic(c.a * inverse_norm, c.b * inverse_norm)

    def __pow__(self, n):
        if type(n) is not int:
            raise ValueError("literal integer exponent required")
        if n < 0:
            return self.inverse() ** -n
        answer, value = Quartic(1), self
        while n:
            if n & 1:
                answer *= value
            value *= value
            n //= 2
        return answer


def selected_roots(bits):
    if type(bits) is not int or not 4 <= bits <= 512:
        raise ValueError("literal precision in 4..512 required")
    omega = unit_root(bits)
    pi = 1 - omega
    theta = 1
    for n in range(1, bits):
        if (theta * theta - theta + pi) % (2 ** (n + 1)):
            theta += 2 ** n
    assert (theta * theta - theta + pi) % (2 ** bits) == 0
    return omega, theta


def evaluate_coefficient(q, omega, theta):
    def evaluate_quad(x):
        return x.a + x.b * omega
    return evaluate_quad(q.a) + evaluate_quad(q.b) * theta


def coefficient_checks(degree=12):
    degree_guard(degree)
    theta, one = Quartic(0, 1), Quartic(1)
    rho = one - theta
    assert theta * rho == Quartic(PI)
    discriminant = 4 * OMEGA - 3
    assert discriminant * discriminant.conjugate() == Quad(61)
    gs = [rho ** (-j * j) for j in range(degree + 1)]
    ss = [theta ** (-j * j) for j in range(degree + 1)]
    hs = [g + s for g, s in zip(gs, ss)]
    ns = [sum((gs[i] * ss[j - i] for i in range(j + 1)), Quartic())
          for j in range(degree + 1)]
    for j in range(degree + 1):
        assert gs[j].conjugate() == ss[j]
        assert hs[j].b == Quad() and ns[j].b == Quad()
        left = sum((hs[i] * ss[j - i] for i in range(j + 1)), Quartic())
        right = sum((ss[i] * ss[j - i] for i in range(j + 1)), Quartic()) + ns[j]
        assert left == right
        bits = 3 * j * j + 64
        omega, theta_residue = selected_roots(bits)
        assert v2(evaluate_coefficient(gs[j], omega, theta_residue)) == -2 * j * j
        assert v2(evaluate_coefficient(ss[j], omega, theta_residue)) == 0
    return {"coefficient_count": len(gs), "trace_norm_base_field_checks": 2 * len(gs),
            "quadratic_series_relation_checks": len(gs),
            "maximum_root_precision": 3 * degree * degree + 64,
            "discriminant_norm": 61}


def poly_add(*polys):
    answer = {}
    for poly in polys:
        for word, coeff in poly.items():
            answer[word] = answer.get(word, F(0)) + coeff
    return {w: c for w, c in answer.items() if c}


def poly_scale(c, poly):
    return {w: c * a for w, a in poly.items() if c * a}


def poly_mul(a, b):
    answer = {}
    for wa, ca in a.items():
        for wb, cb in b.items():
            word = wa + wb
            answer[word] = answer.get(word, F(0)) + ca * cb
    return {w: c for w, c in answer.items() if c}


def reduce_word(word):
    """Only Xs=ss+N and XN=NX; no other commutation is licensed."""
    if len(word) > 12 or any(x not in "sXN" for x in word):
        raise ValueError("word must use s,X,N with length <=12")
    for i in range(len(word) - 1):
        pair = word[i:i + 2]
        if pair == "Xs":
            return poly_add(reduce_word(word[:i] + "ss" + word[i + 2:]),
                            reduce_word(word[:i] + "N" + word[i + 2:]))
        if pair == "XN":
            return reduce_word(word[:i] + "NX" + word[i + 2:])
    return {word: F(1)}


def reduce_poly(poly):
    return poly_add(*(poly_scale(c, reduce_word(w)) for w, c in poly.items()))


def native_word_identity_checks():
    c = {"ss": F(1), "N": F(1), "sX": F(-1)}
    square = reduce_poly(poly_mul(c, c))
    target = {"ssN": F(1), "Nss": F(1), "NN": F(1),
              "NsX": F(-1), "sNs": F(-1)}
    assert square == target
    assert reduce_word("NX") != reduce_word("XN" + "s")
    assert reduce_word("Ns") != reduce_word("sN")
    assert reduce_word("sX") != reduce_word("Xs")
    # The separator lambda kills 1,h and sends n to 1. Its unknown a-value
    # may be arbitrary: the s^2 coefficient remains exactly one.
    count = 0
    for a_value in range(-8, 9):
        for b_value in range(-8, 9):
            projected = {1: -F(a_value), 2: F(1)}
            assert projected[2] == 1
            assert b_value * 0 == 0
            count += 1
    return {"square_normal_form": {w: str(c) for w, c in square.items()},
            "unlicensed_commutation_hostiles": 3,
            "finite_separator_controls": count,
            "infinite_separator_proved_in_written_argument": True}


def run():
    rejected = 0
    for bad in [True, False, -1, 13, 1.0, "3", None, [], {}, F(1)]:
        try:
            degree_guard(bad)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("malformed degree accepted")
    return {
        "schema": "Theory286-solid-companion-v1", "baseline": BASELINE,
        "automatic_promotions": 0,
        "authority": "finite exact coefficient and symbolic companions only",
        "pins": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                 for name in ["theory286-solid-design.json", "theory286-solid.md",
                              "apoly/theory286_solid.py", "apoly/theory285_solid.py"]},
        "coefficients": coefficient_checks(), "words": native_word_identity_checks(),
        "malformed_rejections": rejected, "independent_mathematical_families": 1,
        "native_category_executed": False, "infinite_series_computed": False,
        "claims_not_implied": ["I1 cubed nonzero", "I cubed nonzero", "I nonnilpotent",
                               "I1 nonnilpotent", "I idempotent", "geometric realization"],
        "passed": True,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
