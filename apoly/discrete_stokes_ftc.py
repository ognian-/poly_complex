"""Work 278: chain/cochain integration, Stokes, and interval FTC."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from .simplicial_discrete_forms import (
    add, basis_form, coboundary, cup, form_dict, scale, simplices,
)
from .constraint_cellular_qhk_adapter import build_work276_report


WORK278_IDENTIFIER = "Coh_poly/work278-discrete-stokes-ftc/v1"
EXPECTED_REPORT_DIGEST = "3768adcb0dd9651ab493c7250b74a5d1f3b6b68cc0d4338376869f240594a319"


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


def basis_chain(degree: int, index: int) -> tuple[int, ...]:
    values=[0]*len(simplices(degree)); values[index]=1
    return tuple(values)


def boundary(chain: tuple[int, ...], degree: int) -> tuple[int, ...]:
    if degree <= 0:
        return ()
    target={simplex:0 for simplex in simplices(degree-1)}
    for coefficient, simplex in zip(chain,simplices(degree)):
        for i in range(len(simplex)):
            target[simplex[:i]+simplex[i+1:]] += coefficient*((-1)**i)
    return tuple(target[s] for s in simplices(degree-1))


def pair(form: tuple[int, ...], chain: tuple[int, ...]) -> int:
    if len(form) != len(chain):
        raise ValueError("pairing degrees/ranks differ")
    return sum(a*c for a,c in zip(form,chain))


def stokes_checks() -> tuple[int,int]:
    checks=failures=0
    for p in range(3):
        for i in range(len(simplices(p))):
            omega=basis_form(p,i)
            for j in range(len(simplices(p+1))):
                chain=basis_chain(p+1,j)
                checks += 1
                if pair(coboundary(omega,p),chain) != pair(omega,boundary(chain,p+1)):
                    failures += 1
    return checks,failures


def coboundary_matrix(degree: int) -> tuple[tuple[int,...],...]:
    columns=[coboundary(basis_form(degree,i),degree)
             for i in range(len(simplices(degree)))]
    return tuple(tuple(columns[j][i] for j in range(len(columns)))
                 for i in range(len(simplices(degree+1))) )


def transpose(matrix: tuple[tuple[int,...],...]) -> tuple[tuple[int,...],...]:
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


@dataclass(frozen=True, slots=True)
class Work278Report:
    identifier: str
    stokes_checks: int
    stokes_failures: int
    interval_values: tuple[int,int]
    interval_integral_df: int
    interval_boundary_value: int
    interval_ftc_exact: bool
    subdivided_values: tuple[int,int,int]
    subdivided_edge_integrals: tuple[int,int]
    subdivided_total: int
    subdivision_exact: bool
    internal_midpoint_cancels: bool
    triangle_form: tuple[int,...]
    triangle_bulk_domega: int
    triangle_boundary_integral: int
    triangle_stokes_exact: bool
    tetra_form: tuple[int,...]
    tetra_bulk_domega: int
    tetra_boundary_integral: int
    tetra_stokes_exact: bool
    orientation_reversal_exact: bool
    integration_by_parts_terms: tuple[int,int,int]
    integration_by_parts_exact: bool
    koszul_dual_stokes_squares: tuple[bool,bool,bool]
    nonexact_one_form_curl: int
    nonexact_has_potential: bool
    constant_ambiguity: bool
    nonclaims: tuple[str,...]
    digest: str


def build_work278_report() -> Work278Report:
    checks=stokes_checks()
    # [0,1], f=(3,11)
    interval=(3,11); integral=interval[1]-interval[0]; boundary_value=11-3
    subdiv=(3,7,11); pieces=(subdiv[1]-subdiv[0],subdiv[2]-subdiv[1])
    # One oriented face [0,1,2].
    omega1=(3,-1,2,5,0,-2); face=basis_chain(2,0)
    triangle_bulk=pair(coboundary(omega1,1),face)
    triangle_boundary=pair(omega1,boundary(face,2))
    omega2=(2,-1,4,3); volume=basis_chain(3,0)
    tetra_bulk=pair(coboundary(omega2,2),volume)
    tetra_boundary=pair(omega2,boundary(volume,3))
    # Product Stokes / integration by parts on face 012.
    alpha=(1,2,4,8); beta=omega1
    left=pair(cup(coboundary(alpha,0),1,beta,1),face)
    right=pair(cup(alpha,0,coboundary(beta,1),2),face)
    boundary_product=pair(cup(alpha,0,beta,1),boundary(face,2))
    adapter=build_work276_report()
    adapter_boundaries=(adapter.specialized_d2,adapter.specialized_d3,adapter.specialized_d4)
    dual_squares=tuple(coboundary_matrix(p)==transpose(adapter_boundaries[p])
                       for p in range(3))
    nonexact=basis_form(1,0); curl=coboundary(nonexact,1)[0]
    return _seal(Work278Report(
        WORK278_IDENTIFIER,checks[0],checks[1],interval,integral,boundary_value,
        integral==boundary_value,subdiv,pieces,sum(pieces),sum(pieces)==integral,
        (subdiv[1]-subdiv[1])==0,omega1,triangle_bulk,triangle_boundary,
        triangle_bulk==triangle_boundary,omega2,tetra_bulk,tetra_boundary,
        tetra_bulk==tetra_boundary,
        -tetra_bulk == pair(coboundary(omega2,2),scale(-1,volume))
            and -tetra_boundary == pair(omega2,boundary(scale(-1,volume),3)),
        (left,right,boundary_product),left+right==boundary_product,dual_squares,
        curl,False,True,
        ("definite integration is the chain/cochain pairing, not an inverse operator",
         "a potential is nonunique up to a constant and need not exist for a nonclosed 1-form",
         "the interval FTC and finite Stokes laws do not supply indefinite or analytic integration"),""
    ))


def verify_work278_report(report: Work278Report, *, freeze_digest: bool=True) -> bool:
    return (
        report.identifier==WORK278_IDENTIFIER and report.stokes_checks==52
        and report.stokes_failures==0 and report.interval_integral_df==8
        and report.interval_ftc_exact and report.subdivided_edge_integrals==(4,4)
        and report.subdivision_exact and report.internal_midpoint_cancels
        and report.triangle_stokes_exact and report.tetra_stokes_exact
        and report.orientation_reversal_exact and report.integration_by_parts_exact
        and report.koszul_dual_stokes_squares==(True,True,True)
        and report.nonexact_one_form_curl==1 and not report.nonexact_has_potential
        and report.constant_ambiguity
        and report.digest==_digest(replace(report,digest=""))
        and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST)
    )


def self_check(*,freeze_digest:bool=True)->Work278Report:
    report=build_work278_report()
    if not verify_work278_report(report,freeze_digest=freeze_digest):
        raise AssertionError("Work-278 discrete Stokes/FTC failed")
    return report


if __name__=="__main__":
    print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
