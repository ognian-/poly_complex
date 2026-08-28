"""Work 274: separate regularity, ramification, singularity, and domain loss."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

import sympy as sp


WORK274_IDENTIFIER = "Coh_poly/work274-constraint-singularity-controls/v1"
EXPECTED_REPORT_DIGEST = "bb569931ee5cbb1d192b728f8237fa24775f32d84cbdac66062f3957a07d04db"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {k: _canonical(v) for k, v in asdict(value).items()}
    if type(value) in (tuple, list, dict):
        if type(value) is dict:
            return {str(k): _canonical(v) for k, v in sorted(value.items())}
        return [_canonical(v) for v in value]
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class LocusPanel:
    identifier: str
    equation: str
    point: tuple[str, str]
    full_jacobian: tuple[str, str]
    full_rank: int
    vertical_derivative: str
    projection_regular: bool
    classification: str


def locus_panels() -> tuple[LocusPanel, ...]:
    x, y = sp.symbols("x y")
    fixtures = (
        ("inverse", x*y-1, (sp.Rational(2), sp.Rational(1, 2))),
        ("root-away", y**2-x, (sp.Rational(4), sp.Rational(2))),
        ("root-origin", y**2-x, (sp.Rational(0), sp.Rational(0))),
        ("cusp-origin", y**2-x**3, (sp.Rational(0), sp.Rational(0))),
    )
    rows = []
    for name, f, point in fixtures:
        row = (sp.diff(f, x).subs({x: point[0], y: point[1]}),
               sp.diff(f, y).subs({x: point[0], y: point[1]}))
        rank = sp.Matrix([row]).rank()
        vertical = row[1]
        regular_projection = vertical != 0
        if rank == 0:
            classification = "singular-locus-point"
        elif not regular_projection:
            classification = "smooth-locus-but-ramified-projection"
        else:
            classification = "smooth-locus-and-regular-projection"
        rows.append(LocusPanel(name, str(f), tuple(map(str, point)),
                               tuple(map(str, row)), rank, str(vertical),
                               bool(regular_projection), classification))
    return tuple(rows)


def root_fibers(prime: int) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((x, tuple(y for y in range(prime) if (y*y-x) % prime == 0))
                 for x in range(prime))


@dataclass(frozen=True, slots=True)
class Work274Report:
    identifier: str
    panels: tuple[LocusPanel, ...]
    inverse_guard: str
    root_fibers_f5: tuple[tuple[int, tuple[int, ...]], ...]
    root_branch_fiber_size: int
    root_generic_observed_fiber_size: int
    root_origin_full_smooth: bool
    root_origin_projection_ramified: bool
    cusp_origin_singular: bool
    cusp_tangent_dimension: int
    nonregular_equations: tuple[str, str]
    primitive_syzygy: tuple[str, str]
    syzygy_residual: str
    koszul_multiple_relation: str
    characteristic_two_vertical_derivative: str
    characteristic_two_warning: str
    domain_loss_control: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work274_report() -> Work274Report:
    x, y = sp.symbols("x y")
    f1, f2 = x**2, x*y
    syzygy = (y, -x)
    residual = sp.expand(syzygy[0]*f1 + syzygy[1]*f2)
    panels = locus_panels()
    return _seal(Work274Report(
        WORK274_IDENTIFIER, panels, "x!=0", root_fibers(5),
        len(root_fibers(5)[0][1]), max(len(fiber) for _, fiber in root_fibers(5)),
        panels[2].full_rank == 1, not panels[2].projection_regular,
        panels[3].full_rank == 0, 2 - panels[3].full_rank,
        (str(f1), str(f2)), tuple(map(str, syzygy)), str(residual),
        "(f2,-f1)=x*(y,-x), so the primitive syzygy is not a polynomial multiple of the Koszul generator",
        "0", "in characteristic 2 the vertical derivative of y^2-x vanishes identically",
        "the zero elimination ideal closes x!=0 to the whole affine line",
        ("ramification of a projection is not singularity of the source variety",
         "set-theoretic fiber counts do not detect inseparability",
         "rank and regularity depend on the coefficient ring and chosen projection"), ""
    ))


def verify_work274_report(report: Work274Report, *, freeze_digest: bool = True) -> bool:
    classes = tuple(p.classification for p in report.panels)
    return (
        report.identifier == WORK274_IDENTIFIER and len(report.panels) == 4
        and classes == ("smooth-locus-and-regular-projection",
                        "smooth-locus-and-regular-projection",
                        "smooth-locus-but-ramified-projection",
                        "singular-locus-point")
        and report.root_fibers_f5 == ((0, (0,)), (1, (1, 4)), (2, ()),
                                      (3, ()), (4, (2, 3)))
        and report.root_branch_fiber_size == 1
        and report.root_generic_observed_fiber_size == 2
        and report.root_origin_full_smooth and report.root_origin_projection_ramified
        and report.cusp_origin_singular and report.cusp_tangent_dimension == 2
        and report.primitive_syzygy == ("y", "-x")
        and report.syzygy_residual == "0"
        and report.characteristic_two_vertical_derivative == "0"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest: bool = True) -> Work274Report:
    report = build_work274_report()
    if not verify_work274_report(report, freeze_digest=freeze_digest):
        raise AssertionError("Work-274 singularity controls failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
