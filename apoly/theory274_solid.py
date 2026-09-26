"""Exact finite shadows of Theory274's bounded-pole relation-lifting maps.

This is a verifier for supplied finite integral Laurent-polynomial matrices,
not a solver for formal power-series relations.  It neither constructs solid
objects nor decides cellularity.  The all-index proofs are in theory274-solid.md.
"""

from __future__ import annotations

from dataclasses import dataclass
import json

from theory273_solid import LaurentPolynomial as LP, ONE, ZERO


@dataclass(frozen=True)
class Matrix:
    rows: tuple[tuple[LP, ...], ...]
    ncols: int

    def __post_init__(self) -> None:
        if type(self.ncols) is not int or self.ncols < 0:
            raise ValueError("The column count must be an exact nonnegative integer")
        if any(len(row) != self.ncols for row in self.rows):
            raise ValueError("All rows must have the declared column count")
        if any(type(entry) is not LP for row in self.rows for entry in row):
            raise TypeError("Entries must be exact integral Laurent polynomials")

    @property
    def nrows(self) -> int:
        return len(self.rows)

    @property
    def is_zero(self) -> bool:
        return all(entry == ZERO for row in self.rows for entry in row)

    @property
    def pole_order(self) -> int:
        return max((entry.pole_order for row in self.rows for entry in row), default=0)

    def shift(self, exponent: int) -> Matrix:
        if type(exponent) is not int:
            raise TypeError("The Laurent shift must be an exact integer")
        return Matrix(tuple(tuple(x.shift(exponent) for x in row) for row in self.rows), self.ncols)

    def __matmul__(self, other: Matrix) -> Matrix:
        if self.ncols != other.nrows:
            raise ValueError("The matrix product has incompatible dimensions")
        return Matrix(
            tuple(
                tuple(
                    sum((self.rows[i][k] * other.rows[k][j] for k in range(self.ncols)), ZERO)
                    for j in range(other.ncols)
                )
                for i in range(self.nrows)
            ),
            other.ncols,
        )


@dataclass(frozen=True)
class RelationLift:
    """Rows of sections = coefficients @ kernel_rows; kernel_rows @ relation = 0.

    Coordinates are finite samples.  `section_bound` clears every supplied
    section and coefficient, and `relation_bound` clears the relation matrix.
    Kernel rows must be integral (nonnegative Laurent degrees).
    """

    sections: Matrix
    relation: Matrix
    kernel_rows: Matrix
    coefficients: Matrix
    section_bound: int
    relation_bound: int

    def verify(self) -> dict[str, bool]:
        for bound in (self.section_bound, self.relation_bound):
            if type(bound) is not int or bound < 0:
                raise ValueError("Supplied pole bounds must be exact nonnegative integers")
        if (
            self.sections.ncols != self.relation.nrows
            or self.kernel_rows.ncols != self.relation.nrows
            or self.coefficients.nrows != self.sections.nrows
            or self.coefficients.ncols != self.kernel_rows.nrows
        ):
            raise ValueError("Supplied lifting data have inconsistent shapes")
        return {
            "section_bound_clears_sections": self.sections.shift(self.section_bound).pole_order == 0,
            "section_bound_clears_coefficients": self.coefficients.shift(self.section_bound).pole_order == 0,
            "relation_bound_clears_matrix": self.relation.shift(self.relation_bound).pole_order == 0,
            "kernel_rows_are_integral": self.kernel_rows.pole_order == 0,
            "factorization": self.sections == self.coefficients @ self.kernel_rows,
            "kernel_identity": (self.kernel_rows @ self.relation).is_zero,
            "section_relation": (self.sections @ self.relation).is_zero,
        }


def sample_lift(bound: int, coordinates: int) -> RelationLift:
    """Finite samples of w=(-t*z,z), D=t^-2*(1,t)^T, T=(-t,1)."""
    if type(bound) is not int or bound < 0:
        raise ValueError("The bound must be an exact nonnegative integer")
    if type(coordinates) is not int or coordinates < 0:
        raise ValueError("The coordinate count must be an exact nonnegative integer")
    kernel = Matrix(((LP.monomial(1, -1), ONE),), 2)
    relation = Matrix(((LP.monomial(-2),), (LP.monomial(-1),)), 1)
    coefficients = Matrix(
        tuple((LP.from_terms(((-bound, j + 1), (j + 1, -1))),) for j in range(coordinates)),
        1,
    )
    return RelationLift(coefficients @ kernel, relation, kernel, coefficients, bound, 2)


def receipt() -> dict[str, object]:
    cases = [(bound, width) for bound in (0, 1, 4, 17) for width in (0, 1, 3, 9)]
    checks = [sample_lift(bound, width).verify() for bound, width in cases]
    assert all(all(check.values()) for check in checks)
    return {
        "schema": "Theory274SolidFiniteMatrix-v1",
        "authority": "exact finite Laurent-matrix identities only",
        "examples": len(cases),
        "identities_checked": sum(len(check) for check in checks),
        "all_supplied_lifts_valid": True,
        "native_solid_category_evaluator": False,
        "formal_series_relation_solver": False,
        "infinite_index_enumerator": False,
        "finite_checks_prove_infinite_claims": False,
        "all_index_proof": "theory274-solid.md",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
