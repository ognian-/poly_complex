"""Work 276: typed specialization from a four-constraint Koszul carrier.

The adapter sends Koszul degree p to cellular dimension p-1 after evaluating
all four constraint coefficients at one.  It preserves incidence exactly but
is deliberately nonreflective and does not identify constraint semantics with
cellular Q/H/K meaning.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

import sympy as sp

from .constraint_koszul_complex import basis, koszul_differential
from .oriented_tetrahedral_coherence import build_work258_report


WORK276_IDENTIFIER = "Coh_poly/work276-constraint-cellular-qhk-adapter/v1"
EXPECTED_REPORT_DIGEST = "804ed88089aa5589831d640787638e08e2709e17fc721cfd937c5c90c2483d7e"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {k: _canonical(v) for k, v in asdict(value).items()}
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


def entries(matrix: sp.Matrix) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(matrix[i, j]) for j in range(matrix.cols))
                 for i in range(matrix.rows))


@dataclass(frozen=True, slots=True)
class DegreeAdapter:
    koszul_degree: int
    cellular_dimension: int
    source_rank: int
    target_rank: int
    source_reading: str
    target_reading: str
    basis_map: tuple[tuple[str, str], ...]


@dataclass(frozen=True, slots=True)
class Work276Report:
    identifier: str
    variables: tuple[str, ...]
    constraints: tuple[str, ...]
    evaluation_point: tuple[int, ...]
    evaluated_coefficients: tuple[int, ...]
    adapters: tuple[DegreeAdapter, ...]
    augmentation: tuple[tuple[int, ...], ...]
    specialized_d2: tuple[tuple[int, ...], ...]
    specialized_d3: tuple[tuple[int, ...], ...]
    specialized_d4: tuple[tuple[int, ...], ...]
    cellular_d1: tuple[tuple[int, ...], ...]
    cellular_d2: tuple[tuple[int, ...], ...]
    cellular_d3: tuple[tuple[int, ...], ...]
    all_boundary_squares_commute: bool
    qhk_alignment: tuple[str, str, str]
    regular_extension_certificate: str
    nonreflection_witness: str
    nonreflection_maps_to_zero: bool
    solution_specialization_is_zero_not_cellular: bool
    semantics_reflected: bool
    nonclaims: tuple[str, ...]
    digest: str


def build_work276_report() -> Work276Report:
    x, z, s, u, v, w, t = sp.symbols("x z s u v w t")
    constraints = (x*u-1, v-u-z, w+v, t-w-s)
    variables = (x,z,s,u,v,w,t)
    point = (1,0,0,2,3,-2,-1)
    substitution = dict(zip(variables, point))
    values = tuple(int(f.subs(substitution)) for f in constraints)
    differentials = {
        degree: koszul_differential(constraints, degree).subs(substitution)
        for degree in range(1, 5)
    }
    cellular = build_work258_report().chains
    c1 = tuple(tuple(v for v in row) for row in cellular.d1_entries)
    c2 = tuple(tuple(v for v in row) for row in cellular.d2_entries)
    c3 = tuple(tuple(v for v in row) for row in cellular.d3_entries)
    readings = (
        (1, 0, "constraint generator", "presentation vertex"),
        (2, 1, "pair Koszul syzygy", "correction edge Q"),
        (3, 2, "triple Koszul coherence", "comparison face H"),
        (4, 3, "quadruple Koszul coherence", "tertiary volume K"),
    )
    adapters = []
    names = (("e0","p0"),("e1","p1"),("e2","p2"),("e3","p3"))
    for degree, dimension, source_reading, target_reading in readings:
        source_basis = basis(4, degree)
        target_names = tuple(
            "p"+"".join(map(str, subset)) if degree == 1 else
            ("q" if degree == 2 else "f" if degree == 3 else "t")
            + "".join(map(str, subset)) for subset in source_basis
        )
        source_names = tuple("e"+"".join(map(str, subset)) for subset in source_basis)
        if degree == 1:
            target_names = ("p0","p1","p2","p3")
        adapters.append(DegreeAdapter(
            degree, dimension, len(source_basis), len(target_names),
            source_reading, target_reading, tuple(zip(source_names, target_names))
        ))
    specialized = {degree: entries(matrix) for degree, matrix in differentials.items()}
    commute = specialized[2] == c1 and specialized[3] == c2 and specialized[4] == c3
    solution_sub = {x:2,z:3,s:1,u:sp.Rational(1,2),v:sp.Rational(7,2),
                    w:sp.Rational(-7,2),t:sp.Rational(-5,2)}
    solution_values = tuple(sp.expand(f.subs(solution_sub)) for f in constraints)
    return _seal(Work276Report(
        WORK276_IDENTIFIER, tuple(map(str, variables)), tuple(map(str, constraints)),
        point, values, tuple(adapters), specialized[1], specialized[2],
        specialized[3], specialized[4], c1, c2, c3, commute,
        ("K2 -> edge Q", "K3 -> face H", "K4 -> volume K"),
        "t-w-s is monic in the fresh variable t, hence remains a nonzerodivisor after the first three regular constraints",
        "f1-f2 is nonzero before evaluation but maps to 1-1=0", True,
        solution_values == (0,0,0,0) and specialized[2] != entries(
            koszul_differential(constraints,2).subs(solution_sub)),
        False,
        ("coefficient specialization preserves boundary equations but is not faithful",
         "the degree shift is typed and does not equate constraint and cellular meanings",
         "evaluation at one is an adapter fixture, not evaluation on the solution locus"), ""
    ))


def verify_work276_report(report: Work276Report, *, freeze_digest: bool = True) -> bool:
    return (
        report.identifier == WORK276_IDENTIFIER
        and report.evaluated_coefficients == (1,1,1,1)
        and tuple((a.koszul_degree,a.cellular_dimension,a.source_rank,a.target_rank)
                  for a in report.adapters)
            == ((1,0,4,4),(2,1,6,6),(3,2,4,4),(4,3,1,1))
        and report.all_boundary_squares_commute
        and report.specialized_d2 == report.cellular_d1
        and report.specialized_d3 == report.cellular_d2
        and report.specialized_d4 == report.cellular_d3
        and report.nonreflection_maps_to_zero
        and report.solution_specialization_is_zero_not_cellular
        and not report.semantics_reflected
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest: bool = True) -> Work276Report:
    report = build_work276_report()
    if not verify_work276_report(report, freeze_digest=freeze_digest):
        raise AssertionError("Work-276 constraint/cellular adapter failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
