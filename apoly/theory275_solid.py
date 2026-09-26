"""Exact finite shadows of native shift and recurrence constructions.

Reuses the pinned Laurent and matrix data types. This does not evaluate solid
objects, decide infinite column support, or compute arbitrary formal series.
"""

from __future__ import annotations

from dataclasses import dataclass
import json

from theory274_solid import LP, Matrix, ONE, ZERO

MINUS_ONE = LP.monomial(0, -1)


def natural(value: int, *, positive: bool = False) -> None:
    if type(value) is not int or value < int(positive):
        raise ValueError("Expected an exact nonnegative integer (positive if required)")


def identity(n: int) -> Matrix:
    natural(n)
    return Matrix(tuple(tuple(ONE if i == j else ZERO for j in range(n)) for i in range(n)), n)


def add(a: Matrix, b: Matrix) -> Matrix:
    if (a.nrows, a.ncols) != (b.nrows, b.ncols):
        raise ValueError("Matrix addition requires matching shapes")
    return Matrix(tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a.rows, b.rows)), a.ncols)


def scale(a: Matrix, scalar: LP) -> Matrix:
    if type(scalar) is not LP:
        raise TypeError("The scalar must be an exact Laurent polynomial")
    return Matrix(tuple(tuple(scalar * x for x in row) for row in a.rows), a.ncols)


def minus(a: Matrix, b: Matrix) -> Matrix:
    return add(a, scale(b, MINUS_ONE))


def truncate(a: Matrix, precision: int) -> Matrix:
    natural(precision, positive=True)
    if a.pole_order:
        raise ValueError("t-adic truncation here requires integral coefficients")
    return Matrix(tuple(tuple(LP(tuple((e, c) for e, c in x.terms if e < precision)) for x in row) for row in a.rows), a.ncols)


def check_common_pole(a: Matrix, bound: int) -> None:
    """Validate only the supplied finite entries, never an unseen infinite tail."""
    natural(bound)
    if a.pole_order > bound:
        raise ValueError("The supplied pole bound fails on the finite input")


def recurrence(coefficients: tuple[LP, ...], initial: tuple[LP, ...], forcing: tuple[LP, ...]) -> tuple[LP, ...]:
    if not coefficients or any(type(x) is not LP for x in coefficients + initial + forcing):
        raise TypeError("Supply nonempty exact Laurent-polynomial coefficients and exact data")
    if coefficients[-1] != ONE:
        raise ValueError("Forward recurrence certificate requires monic coefficients")
    if any(x.pole_order for x in coefficients):
        raise ValueError("Forward G-kernel certificate requires integral t-coefficients")
    degree = len(coefficients) - 1
    if len(initial) != degree:
        raise ValueError("Initial-data length must equal the degree")
    result = list(initial)
    for n, target in enumerate(forcing):
        correction = sum((coefficients[i] * result[n + i] for i in range(degree)), ZERO)
        result.append(target + MINUS_ONE * correction)
    return tuple(result)


@dataclass(frozen=True)
class RecurrenceCertificate:
    coefficients: tuple[LP, ...]
    operator: Matrix
    right_inverse: Matrix
    kernel: Matrix
    initial_projection: Matrix

    def verify(self) -> dict[str, bool]:
        d = len(self.coefficients) - 1
        n = self.operator.nrows
        error = self.kernel @ self.initial_projection
        return {
            "right_inverse": self.operator @ self.right_inverse == identity(n),
            "finite_column_residual": self.right_inverse @ self.operator == minus(identity(n + d), error),
            "kernel_equation": (self.operator @ self.kernel).is_zero,
            "initial_recovery": self.initial_projection @ self.kernel == identity(d),
            "residual_columns_after_degree_zero": all(x == ZERO for row in error.rows for x in row[d:]),
            "no_negative_coefficient_poles": not self.right_inverse.pole_order and not self.kernel.pole_order,
        }


def certificate(coefficients: tuple[LP, ...], outputs: int) -> RecurrenceCertificate:
    natural(outputs, positive=True)
    recurrence(coefficients, (ZERO,) * (len(coefficients) - 1), ())
    d, n = len(coefficients) - 1, outputs
    op = Matrix(tuple(tuple(coefficients[j - i] if 0 <= j - i <= d else ZERO for j in range(n + d)) for i in range(n)), n + d)
    s_columns = tuple(recurrence(coefficients, (ZERO,) * d, tuple(ONE if i == j else ZERO for i in range(n))) for j in range(n))
    k_columns = tuple(recurrence(coefficients, tuple(ONE if i == j else ZERO for i in range(d)), (ZERO,) * n) for j in range(d))
    right = Matrix(tuple(tuple(s_columns[j][i] for j in range(n)) for i in range(n + d)), n)
    kernel = Matrix(tuple(tuple(k_columns[j][i] for j in range(d)) for i in range(n + d)), d)
    projection = Matrix(tuple(tuple(ONE if i == j else ZERO for j in range(n + d)) for i in range(d)), n + d)
    return RecurrenceCertificate(coefficients, op, right, kernel, projection)


def shift_certificate(n: int) -> dict[str, bool]:
    natural(n, positive=True)
    left = Matrix(tuple(tuple(ONE if j == i + 1 else ZERO for j in range(n + 1)) for i in range(n)), n + 1)
    right = Matrix(tuple(tuple(ONE if i == j + 1 else ZERO for j in range(n)) for i in range(n + 1)), n)
    prefix = Matrix(tuple(tuple(ONE if i == j == 0 else ZERO for j in range(n + 1)) for i in range(n + 1)), n + 1)
    return {"LU": left @ right == identity(n), "UL": right @ left == minus(identity(n + 1), prefix)}


def complete_unit_certificate(size: int, precision: int) -> dict[str, bool]:
    natural(size, positive=True)
    natural(precision, positive=True)
    left = Matrix(tuple(tuple(ONE if j == i + 1 else ZERO for j in range(size)) for i in range(size)), size)
    term = identity(size)
    inverse = Matrix(tuple((ZERO,) * size for _ in range(size)), size)
    for k in range(precision):
        inverse = add(inverse, scale(term, LP.monomial(k)))
        term = term @ left
    operator = minus(identity(size), scale(left, LP.monomial(1)))
    return {
        "left_inverse_mod_t_power": truncate(inverse @ operator, precision) == identity(size),
        "right_inverse_mod_t_power": truncate(operator @ inverse, precision) == identity(size),
    }


def reconstruct_nonmonic(initial: int, forcing: tuple[int, ...]) -> tuple[int, ...]:
    if type(initial) is not int or any(type(y) is not int for y in forcing):
        raise TypeError("The divisibility test requires exact integers")
    total = 0
    values = [initial]
    for n, y in enumerate(forcing, 1):
        total += 2 ** (n - 1) * y
        numerator = initial - total
        if numerator % (2 ** n):
            raise ValueError("The claimed integral recurrence solution fails divisibility")
        values.append(numerator // (2 ** n))
    return tuple(values)


def receipt() -> dict[str, object]:
    polynomials = (
        (ONE,),
        (ZERO, ONE),
        (MINUS_ONE, ONE),
        (LP.monomial(0, 2), ONE),
        (LP.from_terms(((0, 2), (3, -1))), LP.monomial(1, 3), ONE),
        (LP.monomial(2), MINUS_ONE, ZERO, ONE),
    )
    identities = 0
    for coefficients in polynomials:
        for n in (1, 3, 8):
            checks = certificate(coefficients, n).verify()
            assert all(checks.values()), checks
            identities += len(checks)
    for n in (1, 4, 9):
        checks = shift_certificate(n)
        assert all(checks.values())
        identities += len(checks)
    for size in (1, 4, 7):
        for precision in (1, 2, 5):
            checks = complete_unit_certificate(size, precision)
            assert all(checks.values())
            identities += len(checks)
    sequence = tuple((-1) ** n * (n * n + 3) for n in range(12))
    forcing = tuple(sequence[n] - 2 * sequence[n + 1] for n in range(11))
    assert sum(2 ** n * y for n, y in enumerate(forcing)) == sequence[0] - 2 ** 11 * sequence[-1]
    assert reconstruct_nonmonic(sequence[0], forcing) == sequence
    identities += 2
    return {
        "schema": "Theory275SolidFiniteRecurrence-v1",
        "authority": "bounded exact integral Laurent arithmetic only",
        "recurrence_examples": 18,
        "shift_examples": 3,
        "complete_unit_examples": 9,
        "nonmonic_examples": 1,
        "identities_checked": identities,
        "native_solid_category_evaluator": False,
        "formal_series_solver": False,
        "infinite_column_support_decider": False,
        "finite_checks_prove_infinite_claims": False,
        "Lean_verified": False,
        "automatic_promotions": 0,
        "mathematical_family_count": 1,
        "all_index_proof": "theory275-solid.md",
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
