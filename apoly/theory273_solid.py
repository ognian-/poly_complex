"""Finite Laurent checks for the Theory273 solid proof.

This module does not implement solid objects, the cellular adjunction, or
infinite products.  It checks only finite arithmetic used in two guards:
coordinate projections recover coefficients of coordinate-vector relations;
finite Laurent vectors have a common pole bound that need not be uniform
as the finite family grows.  The all-index proof is theory273-solid.md.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
from typing import Iterable


@dataclass(frozen=True)
class LaurentPolynomial:
    """A finite integral Laurent polynomial in canonical sparse form."""

    terms: tuple[tuple[int, int], ...]

    def __post_init__(self) -> None:
        exponents = tuple(exponent for exponent, _ in self.terms)
        if any(type(e) is not int or type(c) is not int for e, c in self.terms):
            raise TypeError("Exponents and coefficients must be exact integers")
        if exponents != tuple(sorted(set(exponents))):
            raise ValueError("Exponents must be unique and increasing")
        if any(coefficient == 0 for _, coefficient in self.terms):
            raise ValueError("Canonical terms must have nonzero coefficients")

    @classmethod
    def from_terms(cls, terms: Iterable[tuple[int, int]]) -> LaurentPolynomial:
        result: dict[int, int] = {}
        for exponent, coefficient in terms:
            if type(exponent) is not int or type(coefficient) is not int:
                raise TypeError("Exponents and coefficients must be exact integers")
            result[exponent] = result.get(exponent, 0) + coefficient
        return cls(tuple((e, c) for e, c in sorted(result.items()) if c))

    @classmethod
    def monomial(cls, exponent: int, coefficient: int = 1) -> LaurentPolynomial:
        return cls.from_terms(((exponent, coefficient),))

    def __add__(self, other: LaurentPolynomial) -> LaurentPolynomial:
        return self.from_terms(self.terms + other.terms)

    def __mul__(self, other: LaurentPolynomial) -> LaurentPolynomial:
        return self.from_terms(
            (e + f, c * d) for e, c in self.terms for f, d in other.terms
        )

    def shift(self, exponent: int) -> LaurentPolynomial:
        return self * self.monomial(exponent)

    @property
    def pole_order(self) -> int:
        return max(0, -self.terms[0][0]) if self.terms else 0


ZERO = LaurentPolynomial(())
ONE = LaurentPolynomial.monomial(0)


def common_pole_order(vector: Iterable[LaurentPolynomial]) -> int:
    """Smallest m >= 0 making this finite vector integral after t**m."""
    return max((entry.pole_order for entry in vector), default=0)


def diagonal_hostile(bound: int) -> LaurentPolynomial:
    """Coordinate j=m+1 of (t**-j), after the proposed clearing t**m."""
    if type(bound) is not int or bound < 0:
        raise ValueError("A proposed common pole bound must be nonnegative")
    return LaurentPolynomial.monomial(-bound - 1).shift(bound)


def coordinate_relation(
    coefficients: tuple[LaurentPolynomial, ...],
) -> tuple[LaurentPolynomial, ...]:
    """Compute sum(c_i e_i) using actual finite coordinate vectors."""
    width = len(coefficients)
    vector = [ZERO] * width
    for index, scalar in enumerate(coefficients):
        basis = [ZERO] * width
        basis[index] = ONE
        vector = [x + scalar * y for x, y in zip(vector, basis)]
    return tuple(vector)


def receipt() -> dict[str, object]:
    bounds = (0, 1, 7, 100)
    coefficients = (
        LaurentPolynomial.from_terms(((-3, 2), (0, -5), (4, 1))),
        LaurentPolynomial.monomial(-8, -3),
        ZERO,
    )
    assert coordinate_relation(coefficients) == coefficients
    for bound in bounds:
        assert diagonal_hostile(bound) == LaurentPolynomial.monomial(-1)
    return {
        "schema": "Theory273SolidFiniteLaurent-v1",
        "authority": "finite exact Laurent arithmetic only",
        "native_solid_category_evaluator": False,
        "finite_checks_prove_infinite_claims": False,
        "coordinate_projection_identity": True,
        "proposed_pole_bounds": list(bounds),
        "remaining_pole_order_at_coordinate_m_plus_1": [
            diagonal_hostile(bound).pole_order for bound in bounds
        ],
        "finite_prefix_lengths": [1, 2, 4, 9],
        "smallest_pole_bound_for_prefix": [
            common_pole_order(LaurentPolynomial.monomial(-j) for j in range(n))
            for n in (1, 2, 4, 9)
        ],
        "all_index_proof": "theory273-solid.md",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))

