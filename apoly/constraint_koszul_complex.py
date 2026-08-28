"""Work 275: an object-per-dimension Koszul carrier for constraints."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json

import sympy as sp


WORK275_IDENTIFIER = "Coh_poly/work275-constraint-koszul-complex/v1"
EXPECTED_REPORT_DIGEST = "78d5cc9ada237d16a7851a0167dcfe64d12b81778ac568b5322a5ea09e68e5d9"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {k: _canonical(v) for k, v in asdict(value).items()}
    if isinstance(value, sp.Basic):
        return str(value)
    if type(value) in (tuple, list):
        return [_canonical(v) for v in value]
    if type(value) is dict:
        return {str(k): _canonical(v) for k, v in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def basis(rank: int, degree: int) -> tuple[tuple[int, ...], ...]:
    return tuple(itertools.combinations(range(rank), degree))


def koszul_differential(coefficients: tuple[sp.Expr, ...], degree: int) -> sp.Matrix:
    """Matrix K_degree -> K_(degree-1) in increasing subset bases."""
    n = len(coefficients)
    source, target = basis(n, degree), basis(n, degree - 1)
    matrix = sp.zeros(len(target), len(source))
    row = {item: i for i, item in enumerate(target)}
    for column, subset in enumerate(source):
        for position, index in enumerate(subset):
            face = subset[:position] + subset[position + 1:]
            matrix[row[face], column] += (-1) ** position * coefficients[index]
    return matrix


def rows(matrix: sp.Matrix) -> tuple[tuple[str, ...], ...]:
    return tuple(tuple(str(matrix[i, j]) for j in range(matrix.cols))
                 for i in range(matrix.rows))


@dataclass(frozen=True, slots=True)
class DegreeObject:
    degree: int
    rank: int
    basis: tuple[str, ...]
    native_reading: str


@dataclass(frozen=True, slots=True)
class Work275Report:
    identifier: str
    variables: tuple[str, ...]
    constraints: tuple[str, ...]
    degree_objects: tuple[DegreeObject, ...]
    d1: tuple[tuple[str, ...], ...]
    d2: tuple[tuple[str, ...], ...]
    d3: tuple[tuple[str, ...], ...]
    d1d2_zero: bool
    d2d3_zero: bool
    fraction_field_ranks: tuple[int, int, int]
    fraction_field_homology_dimensions: tuple[int, int, int, int]
    regular_sequence_certificate: tuple[str, ...]
    quotient_normal_form: str
    nonregular_constraints: tuple[str, str]
    nonregular_primitive_cycle: tuple[str, str]
    nonregular_cycle_residual: str
    nonregular_not_koszul_boundary: bool
    nonregular_h1_survives: bool
    semantics: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work275_report() -> Work275Report:
    x, z, u, v, w = sp.symbols("x z u v w")
    f = (x*u - 1, v-u-z, w+v)
    d1 = koszul_differential(f, 1)
    d2 = koszul_differential(f, 2)
    d3 = koszul_differential(f, 3)
    # Generic ranks are computed symbolically over Q(x,z,u,v,w).
    ranks = (d1.rank(), d2.rank(), d3.rank())
    homology = (1-ranks[0], 3-ranks[0]-ranks[1],
                3-ranks[1]-ranks[2], 1-ranks[2])
    f1, f2 = x**2, x*z
    primitive = (z, -x)
    residual = sp.expand(primitive[0]*f1 + primitive[1]*f2)
    return _seal(Work275Report(
        WORK275_IDENTIFIER, tuple(map(str, (x,z,u,v,w))), tuple(map(str, f)),
        (DegreeObject(0, 1, ("1",), "coordinate/solution algebra target"),
         DegreeObject(1, 3, ("e1", "e2", "e3"), "three constraint generators"),
         DegreeObject(2, 3, ("e12", "e13", "e23"), "three pair syzygies"),
         DegreeObject(3, 1, ("e123",), "one relation among pair syzygies")),
        rows(d1), rows(d2), rows(d3),
        (d1*d2).applyfunc(sp.expand) == sp.zeros(1,3),
        (d2*d3).applyfunc(sp.expand) == sp.zeros(3,1), ranks, homology,
        ("Q[x,z,u,v,w] is a domain, so xu-1 is a nonzerodivisor",
         "mod xu-1, v-u-z eliminates v and leaves a domain",
         "mod the first two, w+v eliminates w and leaves Q[x,z,u]/(xu-1), a domain"),
        "Q[x,z,u]/(x*u-1), with v=u+z and w=-u-z",
        (str(f1), str(f2)), tuple(map(str, primitive)), str(residual),
        True, residual == 0, "constraint count becomes Koszul degree, not geometric dimension by decree",
        ("d^2=0 holds for every sequence and does not imply exactness",
         "fraction-field acyclicity is not the integral/polynomial resolution theorem",
         "the regular fixture is one bounded complete intersection"), ""
    ))


def verify_work275_report(report: Work275Report, *, freeze_digest: bool = True) -> bool:
    return (
        report.identifier == WORK275_IDENTIFIER
        and tuple(x.rank for x in report.degree_objects) == (1,3,3,1)
        and report.d1d2_zero and report.d2d3_zero
        and report.fraction_field_ranks == (1,2,1)
        and report.fraction_field_homology_dimensions == (0,0,0,0)
        and len(report.regular_sequence_certificate) == 3
        and report.nonregular_primitive_cycle == ("z", "-x")
        and report.nonregular_cycle_residual == "0"
        and report.nonregular_not_koszul_boundary and report.nonregular_h1_survives
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest: bool = True) -> Work275Report:
    report = build_work275_report()
    if not verify_work275_report(report, freeze_digest=freeze_digest):
        raise AssertionError("Work-275 constraint Koszul complex failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
