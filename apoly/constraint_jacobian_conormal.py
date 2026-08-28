"""Work 273: Jacobian, dual-number, and conormal views of constraints."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

import sympy as sp


WORK273_IDENTIFIER = "Coh_poly/work273-constraint-jacobian-conormal/v1"
EXPECTED_REPORT_DIGEST = "12cc5b9cb5220e4bb2e9047c8a5c695e0e0566667769215da93a4ad8de303574"


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {k: _canonical(v) for k, v in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, sp.Basic):
        return str(value)
    if type(value) in (tuple, list):
        return [_canonical(v) for v in value]
    if type(value) is dict:
        return {str(k): _canonical(v) for k, v in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def jacobian(equations: tuple[sp.Expr, ...], variables: tuple[sp.Symbol, ...]) -> sp.Matrix:
    return sp.Matrix([[sp.diff(f, x) for x in variables] for f in equations])


def at(matrix: sp.Matrix, point: dict[sp.Symbol, sp.Rational]) -> sp.Matrix:
    return matrix.applyfunc(lambda entry: sp.factor(entry.subs(point)))


def first_dual_coefficient(
    expression: sp.Expr,
    variables: tuple[sp.Symbol, ...],
    point: tuple[sp.Rational, ...],
    tangent: tuple[sp.Rational, ...],
) -> tuple[sp.Expr, sp.Expr]:
    eps = sp.Symbol("eps")
    substituted = expression.subs({x: p + eps * v
                                   for x, p, v in zip(variables, point, tangent)})
    polynomial = sp.Poly(sp.expand(substituted), eps)
    return sp.factor(polynomial.nth(0)), sp.factor(polynomial.nth(1))


@dataclass(frozen=True, slots=True)
class TangentPanel:
    identifier: str
    variables: tuple[str, ...]
    equations: tuple[str, ...]
    point: tuple[str, ...]
    jacobian: tuple[tuple[str, ...], ...]
    rank: int
    tangent: tuple[str, ...]
    residual: tuple[str, ...]
    dual_constant: tuple[str, ...]
    dual_linear: tuple[str, ...]
    conormal_generators: tuple[str, ...]


def _matrix_rows(matrix: sp.Matrix) -> tuple[tuple[str, ...], ...]:
    return tuple(tuple(str(matrix[i, j]) for j in range(matrix.cols))
                 for i in range(matrix.rows))


def tangent_panel(
    identifier: str,
    variables: tuple[sp.Symbol, ...],
    equations: tuple[sp.Expr, ...],
    point: tuple[sp.Rational, ...],
    tangent: tuple[sp.Rational, ...],
) -> TangentPanel:
    point_map = dict(zip(variables, point))
    j = at(jacobian(equations, variables), point_map)
    vector = sp.Matrix(tangent)
    residual = j * vector
    dual = tuple(first_dual_coefficient(f, variables, point, tangent)
                 for f in equations)
    conormal = tuple(" + ".join(
        f"({sp.diff(f, x)})d{x}" for x in variables if sp.diff(f, x) != 0
    ) for f in equations)
    return TangentPanel(
        identifier, tuple(map(str, variables)), tuple(map(str, equations)),
        tuple(map(str, point)), _matrix_rows(j), j.rank(), tuple(map(str, tangent)),
        tuple(str(x) for x in residual), tuple(str(x[0]) for x in dual),
        tuple(str(x[1]) for x in dual), conormal,
    )


def panels() -> tuple[TangentPanel, ...]:
    x, y = sp.symbols("x y")
    inverse = tangent_panel(
        "regular-inverse", (x, y), (x * y - 1,),
        (sp.Rational(2), sp.Rational(1, 2)),
        (sp.Rational(4), sp.Rational(-1)),
    )
    branch = tangent_panel(
        "root-cover", (x, y), (y**2 - x,),
        (sp.Rational(4), sp.Rational(2)),
        (sp.Rational(4), sp.Rational(1)),
    )
    x, z, u, v = sp.symbols("x z u v")
    composite = tangent_panel(
        "inverse-add-composite", (x, z, u, v),
        (x * u - 1, v - u - z),
        (sp.Rational(2), sp.Rational(3), sp.Rational(1, 2), sp.Rational(7, 2)),
        (sp.Rational(4), sp.Rational(1), sp.Rational(-1), sp.Rational(0)),
    )
    return inverse, branch, composite


@dataclass(frozen=True, slots=True)
class Work273Report:
    identifier: str
    panels: tuple[TangentPanel, ...]
    all_points_solve: bool
    all_tangents_solve_linearization: bool
    dual_numbers_equal_jacobian: bool
    inverse_tangent_dimension: int
    root_tangent_dimension: int
    composite_tangent_dimension: int
    root_implicit_slope: str
    root_eml_expected_slope: str
    composite_chain_tangent: tuple[str, ...]
    conormal_map: str
    exact_sequence_boundary: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work273_report() -> Work273Report:
    rows = panels()
    return _seal(Work273Report(
        WORK273_IDENTIFIER, rows,
        all(all(x == "0" for x in p.dual_constant) for p in rows),
        all(all(x == "0" for x in p.residual) for p in rows),
        all(p.residual == p.dual_linear for p in rows),
        len(rows[0].variables) - rows[0].rank,
        len(rows[1].variables) - rows[1].rank,
        len(rows[2].variables) - rows[2].rank,
        "1/4", "1/(2*y)=1/4 at y=2", ("du=-dx/4", "dv=du+dz"),
        "I/I^2 -> Omega_R tensor A sends [f_i] to df_i",
        "I/I^2 -> Omega_R tensor A -> Omega_A -> 0",
        ("a pointwise rank calculation is not a global smoothness theorem",
         "the root cover is smooth as a curve at the origin although its projection ramifies",
         "a conormal presentation need not be left-exact for arbitrary constraints"), ""
    ))


def verify_work273_report(report: Work273Report, *, freeze_digest: bool = True) -> bool:
    return (
        report.identifier == WORK273_IDENTIFIER
        and tuple(p.identifier for p in report.panels)
            == ("regular-inverse", "root-cover", "inverse-add-composite")
        and report.all_points_solve and report.all_tangents_solve_linearization
        and report.dual_numbers_equal_jacobian
        and (report.inverse_tangent_dimension, report.root_tangent_dimension,
             report.composite_tangent_dimension) == (1, 1, 2)
        and report.root_implicit_slope == "1/4"
        and report.composite_chain_tangent == ("du=-dx/4", "dv=du+dz")
        and all(p.conormal_generators for p in report.panels)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest: bool = True) -> Work273Report:
    report = build_work273_report()
    if not verify_work273_report(report, freeze_digest=freeze_digest):
        raise AssertionError("Work-273 Jacobian/conormal panel failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
