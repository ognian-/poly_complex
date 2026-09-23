"""Exact finite Hensel-style receiver in Q[t]/(t^A).

Run ``python3 apoly/theory252_filtered_hensel.py`` to print a deterministic
JSON receipt.  This is a finite quotient computation, not a formal-series
implementation or a general Hensel theorem.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from typing import Iterable


def q(value: int | str | Fraction) -> Fraction:
    return Fraction(value)


@dataclass(frozen=True)
class Trunc:
    """The canonical A-coefficient representative of Q[t]/(t^A)."""

    c: tuple[Fraction, ...]

    def __post_init__(self) -> None:
        if not self.c:
            raise ValueError("target A must be positive")
        object.__setattr__(self, "c", tuple(q(x) for x in self.c))

    @property
    def A(self) -> int:
        return len(self.c)

    @classmethod
    def of(cls, A: int, coeffs: Iterable[int | str | Fraction]) -> Trunc:
        if A < 1:
            raise ValueError("target A must be positive")
        c = tuple(q(x) for x in coeffs)
        return cls((c[:A] + (q(0),) * A)[:A])

    @classmethod
    def const(cls, A: int, value: int | str | Fraction) -> Trunc:
        return cls.of(A, (value,))

    @classmethod
    def monomial(cls, A: int, degree: int, value: int | str | Fraction = 1) -> Trunc:
        if degree < 0:
            raise ValueError("negative exponent")
        return cls.of(A, (q(0),) * min(degree, A) + (() if degree >= A else (q(value),)))

    def _same(self, other: Trunc) -> None:
        if self.A != other.A:
            raise ValueError("different target quotients")

    def __add__(self, other: Trunc) -> Trunc:
        self._same(other)
        return Trunc(tuple(a + b for a, b in zip(self.c, other.c)))

    def __neg__(self) -> Trunc:
        return Trunc(tuple(-a for a in self.c))

    def __sub__(self, other: Trunc) -> Trunc:
        return self + -other

    def __mul__(self, other: Trunc) -> Trunc:
        self._same(other)
        return Trunc(tuple(sum((self.c[i] * other.c[k - i] for i in range(k + 1)), q(0))
                           for k in range(self.A)))

    def scale(self, scalar: int | str | Fraction) -> Trunc:
        return Trunc(tuple(q(scalar) * x for x in self.c))

    def pow(self, n: int) -> Trunc:
        if n < 0:
            raise ValueError("negative powers need a certified unit inverse")
        out = Trunc.const(self.A, 1)
        for _ in range(n):
            out = out * self
        return out

    def valuation(self) -> int:
        return next((k for k, x in enumerate(self.c) if x), self.A)

    def project(self, B: int) -> Trunc:
        """Canonical quotient projection Q[t]/t^A -> Q[t]/t^B, B<=A."""
        if not 1 <= B <= self.A:
            raise ValueError("projection target must satisfy 1<=B<=A")
        return Trunc.of(B, self.c)

    def inv_unit(self) -> Trunc:
        """Exact triangular local solver for a nonzero constant coefficient."""
        if not self.c[0]:
            raise ValueError("not a unit in the target quotient")
        out = [1 / self.c[0]]
        for k in range(1, self.A):
            out.append(-sum((self.c[i] * out[k - i] for i in range(1, k + 1)), q(0))
                       / self.c[0])
        inverse = Trunc(tuple(out))
        assert self * inverse == Trunc.const(self.A, 1)
        return inverse

    def display(self) -> list[str]:
        return [str(x) for x in self.c]


@dataclass(frozen=True)
class XPolynomial:
    """Coefficients in ascending x-power order, each in Q[t]/(t^A)."""

    coeffs: tuple[Trunc, ...]

    def __post_init__(self) -> None:
        if not self.coeffs or len({c.A for c in self.coeffs}) != 1:
            raise ValueError("need nonempty coefficients in one target quotient")

    @property
    def A(self) -> int:
        return self.coeffs[0].A

    def eval(self, x: Trunc) -> Trunc:
        if x.A != self.A:
            raise ValueError("different target quotients")
        out = Trunc.const(self.A, 0)
        for c in reversed(self.coeffs):
            out = out * x + c
        return out

    def at_constant(self, a: Fraction) -> Fraction:
        return sum((c.c[0] * a**j for j, c in enumerate(self.coeffs)), q(0))

    def derivative_at_constant(self, a: Fraction) -> Fraction:
        return sum((j * c.c[0] * a ** (j - 1)
                    for j, c in enumerate(self.coeffs) if j), q(0))

    def divided_difference(self, x: Trunc, y: Trunc) -> Trunc:
        """q(x,y) with f(x)-f(y)=(x-y)q(x,y), exactly in the quotient."""
        out = Trunc.const(self.A, 0)
        for j, c in enumerate(self.coeffs[1:], 1):
            for i in range(j):
                out = out + c * x.pow(j - 1 - i) * y.pow(i)
        assert self.eval(x) - self.eval(y) == (x - y) * out
        return out


def simple_root_data(f: XPolynomial, a: Fraction) -> Fraction:
    if f.at_constant(a):
        raise ValueError("starting constant is not a root modulo t")
    d = f.derivative_at_constant(a)
    if not d:
        raise ValueError("multiple root: degree-zero derivative has no inverse")
    return d


def frozen_step(f: XPolynomial, a: Fraction, x: Trunc) -> Trunc:
    d = simple_root_data(f, a)
    if x.c[0] != a:
        raise ValueError("iterate left the specified constant-root coset")
    out = x - f.eval(x).scale(1 / d)
    assert out.c[0] == a
    return out


def iterate_lift(f: XPolynomial, a: Fraction) -> tuple[Trunc, list[Trunc]]:
    """N=A-1 is the certified worst-case depth for r0=delta=1."""
    simple_root_data(f, a)
    x = Trunc.const(f.A, a)
    history = [x]
    for _ in range(f.A - 1):
        x = frozen_step(f, a, x)
        history.append(x)
    assert f.eval(x) == Trunc.const(f.A, 0)
    return x, history


def coefficient_lift(f: XPolynomial, a: Fraction) -> Trunc:
    """Independent triangular solve: determine one new coefficient at a time."""
    d = simple_root_data(f, a)
    c = [a] + [q(0)] * (f.A - 1)
    for k in range(1, f.A):
        residual = f.eval(Trunc(tuple(c))).c[k]
        c[k] = -residual / d
        assert f.eval(Trunc(tuple(c))).c[k] == 0
    out = Trunc(tuple(c))
    assert f.eval(out) == Trunc.const(f.A, 0)
    return out


def sqrt_case(A: int) -> XPolynomial:
    return XPolynomial((-(Trunc.const(A, 1) + Trunc.monomial(A, 1)),
                        Trunc.const(A, 0), Trunc.const(A, 1)))


def cubic_case(A: int) -> XPolynomial:
    # x^3 + t*x - (1+2t) = 0, with a=1 and degree-zero derivative 3.
    return XPolynomial((-(Trunc.const(A, 1) + Trunc.monomial(A, 1, 2)),
                        Trunc.monomial(A, 1), Trunc.const(A, 0),
                        Trunc.const(A, 1)))


def exact_ring_checks(A: int = 5) -> dict[str, int]:
    vectors = [Trunc.of(A, v) for v in product((-1, 0, 1), repeat=2)]
    zero, one = Trunc.const(A, 0), Trunc.const(A, 1)
    pairs = triples = projections = 0
    assert Trunc.of(A, (0,) * A + (1,)) == zero
    assert Trunc.monomial(A, A) == zero
    for x in vectors:
        assert x + zero == x and x * one == x and x + -x == zero
        if x.c[0]:
            assert x * x.inv_unit() == one
        for y in vectors:
            pairs += 1
            assert x * y == y * x
            for B in range(1, A + 1):
                projections += 1
                assert (x + y).project(B) == x.project(B) + y.project(B)
                assert (x * y).project(B) == x.project(B) * y.project(B)
            for z in vectors:
                triples += 1
                assert (x * y) * z == x * (y * z)
                assert x * (y + z) == x * y + x * z
    return {"target": A, "vectors": len(vectors), "pairs": pairs,
            "triples": triples, "projection_pairs": projections}


def gain_checks(f: XPolynomial, a: Fraction) -> dict[str, int]:
    A = f.A
    d = simple_root_data(f, a)
    points = list(dict.fromkeys(
        Trunc.of(A, (a, u, v)[:A]) for u, v in product((-1, 0, 1), repeat=2)))
    checked = 0
    for x in points:
        for y in points:
            diff = x - y
            qxy = f.divided_difference(x, y)
            assert qxy.c[0] == d
            assert qxy * qxy.inv_unit() == Trunc.const(A, 1)
            factor = Trunc.const(A, 1) - qxy.scale(1 / d)
            assert factor.valuation() >= 1
            assert frozen_step(f, a, x) - frozen_step(f, a, y) == diff * factor
            assert (frozen_step(f, a, x) - frozen_step(f, a, y)).valuation() >= min(
                A, diff.valuation() + 1)
            checked += 1
    return {"points": len(points), "ordered_pairs": checked,
            "divided_difference_units_checked": checked, "gain": 1}


def case_receipt(name: str, constructor, targets: tuple[int, ...]) -> list[dict]:
    out = []
    for A in targets:
        f = constructor(A)
        a = q(1)
        d = simple_root_data(f, a)
        root, history = iterate_lift(f, a)
        independent = coefficient_lift(f, a)
        assert root == independent
        # The residual and all subsequent steps are zero in this exact quotient.
        assert frozen_step(f, a, root) == root
        assert all(history[k + 1].c[:k + 1] == root.c[:k + 1]
                   for k in range(A - 1))
        out.append({"name": name, "A": A, "a0": str(a), "derivative": str(d),
                    "depth": A - 1, "root": root.display(),
                    "polynomial_residual": f.eval(root).display(),
                    "independent_coefficient_lift_matches": True,
                    "gain_sample": gain_checks(f, a)})
    return out


def hostile_receipts() -> list[dict]:
    A = 5
    t = Trunc.monomial(A, 1)
    t2 = Trunc.monomial(A, 2)
    zero = Trunc.const(A, 0)
    f_no_lift = XPolynomial((-t, zero, Trunc.const(A, 1)))
    f_nonunique = XPolynomial((-t2, zero, Trunc.const(A, 1)))
    for f in (f_no_lift, f_nonunique):
        try:
            simple_root_data(f, q(0))
        except ValueError as exc:
            assert "multiple root" in str(exc)
        else:
            raise AssertionError("multiple root falsely accepted")
    # Every x with x(0)=0 has x^2 coefficient at t equal to zero.
    sample_candidates = [Trunc.of(A, (0, c1, c2))
                         for c1, c2 in product((-1, 0, 1), repeat=2)]
    assert all(f_no_lift.eval(x).c[1] == -1 for x in sample_candidates)
    assert f_nonunique.eval(t) == zero and f_nonunique.eval(-t) == zero and t != -t
    x = Trunc.const(A, 1) + t
    y = Trunc.const(A, 1)
    sqdiff = x * x - y * y
    assert (x - y).valuation() == 1 and sqdiff.valuation() == 1
    return [
        {"name": "multiple_root_no_lift", "equation": "x^2=t", "A": A,
         "derivative": "0", "obstruction_t_coefficient": "-1",
         "sample_constant_zero_candidates_checked": len(sample_candidates)},
        {"name": "multiple_root_nonunique", "equation": "x^2=t^2", "A": A,
         "derivative": "0", "distinct_roots": [t.display(), (-t).display()]},
        {"name": "near_unit_square_zero_gain", "A": A,
         "x_minus_y_valuation": 1, "square_difference_valuation": 1,
         "square_difference": sqdiff.display()},
    ]


def receipt() -> dict:
    return {
        "authority": "exact finite quotient computation; no formal-series or general Hensel claim",
        "receiver": "canonical Fraction coefficient vectors for Q[t]/(t^A), A>=1",
        "algorithm": "frozen derivative iteration x <- x-f(x)/f_x(0,a), depth A-1",
        "ring_checks": exact_ring_checks(),
        "positive_cases": case_receipt("sqrt_1_plus_t", sqrt_case, (1, 2, 4, 8))
                          + case_receipt("cubic_t_dependent", cubic_case, (2, 4, 8)),
        "hostiles": hostile_receipts(),
    }


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("receipt checks require ordinary Python, not -O")
    print(json.dumps(receipt(), indent=2, sort_keys=True))
