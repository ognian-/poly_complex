"""Work 281: topology carried by the solution relation y^2=x over C*."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

import sympy as sp


WORK281_IDENTIFIER="Coh_poly/work281-root-solution-topology-atlas/v1"
EXPECTED_REPORT_DIGEST="029cf7b14ea0f155032ba7cf2a3cc3e8a61a9ebe460f5d3849533e1e67aa17c4"


def _canonical(value):
    if hasattr(value,"__dataclass_fields__"): return {k:_canonical(v) for k,v in asdict(value).items()}
    if type(value) in (tuple,list): return [_canonical(v) for v in value]
    if type(value) is dict: return {str(k):_canonical(v) for k,v in sorted(value.items())}
    return value
def _digest(value): return hashlib.sha256(json.dumps(_canonical(value),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(value): return replace(value,digest=_digest(replace(value,digest="")))


def mat_tuple(matrix:sp.Matrix)->tuple[tuple[int,...],...]:
    return tuple(tuple(int(matrix[i,j]) for j in range(matrix.cols)) for i in range(matrix.rows))


@dataclass(frozen=True,slots=True)
class CoverPanel:
    identifier:str
    monodromy:tuple[int,int]
    d1:tuple[tuple[int,...],...]
    h0_rank:int
    h1_rank:int
    components:int
    global_sections:int
    one_edge_boundary:tuple[int,int]
    two_edge_cycle_boundary:tuple[int,int]
    forgetful_f0:tuple[tuple[int,...],...]
    forgetful_f1:tuple[tuple[int,...],...]
    chain_map_exact:bool


@dataclass(frozen=True,slots=True)
class CarrierReading:
    carrier:str
    retained:str
    forgotten:str


@dataclass(frozen=True,slots=True)
class Work281Report:
    identifier:str
    equation:str
    base_domain:str
    basepoint:int
    point_fiber:tuple[int,int]
    local_tangent_slopes:tuple[str,str]
    connected_cover:CoverPanel
    trivial_cover:CoverPanel
    same_pointwise_fiber:bool
    different_monodromy:bool
    different_homology:bool
    scalar_evaluation_reflects_topology:bool
    monodromy_one_turn:tuple[int,int]
    monodromy_two_turns:tuple[int,int]
    eml_local_branch:str
    eml_continuation_multiplier:str
    eml_branch_switch_exact:bool
    discriminant:str
    discriminant_at_basepoint:int
    discriminant_at_branch:int
    vertical_derivatives:tuple[int,int]
    branch_vertical_derivative:int
    local_factorization:str
    branch_factorization:str
    readings:tuple[CarrierReading,...]
    history_forgetting_reflective:bool
    nonclaims:tuple[str,...]
    digest:str


def cover(identifier:str,connected:bool)->CoverPanel:
    d1=sp.Matrix([[-1,1],[1,-1]]) if connected else sp.zeros(2,2)
    rank=d1.rank(); h0=2-rank; h1=2-rank
    f0=sp.Matrix([[1,1]]); f1=sp.Matrix([[1,1]]); base_d1=sp.zeros(1,1)
    one=d1[:,0]; two=d1*sp.Matrix([1,1])
    return CoverPanel(identifier,(1,0) if connected else (0,1),mat_tuple(d1),h0,h1,h0,
                      0 if connected else 2,tuple(map(int,one)),tuple(map(int,two)),
                      mat_tuple(f0),mat_tuple(f1),f0*d1==base_d1*f1)


def build_work281_report()->Work281Report:
    connected=cover("connected-root-cover",True); trivial=cover("trivial-two-sheet-control",False)
    readings=(
        CarrierReading("constraint relation","the hypersurface y^2-x=0 and projection to x","a chosen analytic branch"),
        CarrierReading("Jacobian/conormal","df=-dx+2y dy and ramification where 2y=0","global monodromy"),
        CarrierReading("local factorization","(y-r)(y+r) after choosing r^2=x","continuation of r around the puncture"),
        CarrierReading("EML sqrt macro","one local principal section and its jet","the second sheet unless branch data is retained"),
        CarrierReading("cellular cover","monodromy, components, H0, H1, and lifted paths","analytic formula for sheet values"),
        CarrierReading("HDAG/fold history","which lifted edge changes sheet and how paths compose","history after projection to the base loop"),
    )
    return _seal(Work281Report(
        WORK281_IDENTIFIER,"y^2=x","C* (discriminant removed)",1,(-1,1),("-1/2","1/2"),
        connected,trivial,True,connected.monodromy!=trivial.monodromy,
        (connected.h0_rank,connected.h1_rank)!=(trivial.h0_rank,trivial.h1_rank),False,
        (1,0),(0,1),"sqrt(x)=exp((1/2)Log(x)) on a chosen chart","exp(pi*i)=-1",True,
        "Disc_y(y^2-x)=4*x",4,0,(-2,2),0,"y^2-x=(y-r)(y+r), r^2=x","at x=0 the two factors coincide as y^2",
        readings,False,
        ("the cellular circle model records the restriction over C*, not the branch point itself",
         "matching point fibers and local slopes does not classify a cover",
         "the EML principal branch is a local section, not a global section of the connected cover"),""
    ))


def verify_work281_report(report:Work281Report,*,freeze_digest:bool=True)->bool:
    c,t=report.connected_cover,report.trivial_cover
    return (
        report.identifier==WORK281_IDENTIFIER and report.point_fiber==(-1,1)
        and (c.h0_rank,c.h1_rank,c.components,c.global_sections)==(1,1,1,0)
        and (t.h0_rank,t.h1_rank,t.components,t.global_sections)==(2,2,2,2)
        and c.chain_map_exact and t.chain_map_exact
        and c.one_edge_boundary==(-1,1) and c.two_edge_cycle_boundary==(0,0)
        and report.same_pointwise_fiber and report.different_monodromy and report.different_homology
        and not report.scalar_evaluation_reflects_topology
        and report.monodromy_two_turns==(0,1) and report.eml_branch_switch_exact
        and report.discriminant_at_basepoint==4 and report.discriminant_at_branch==0
        and report.branch_vertical_derivative==0 and len(report.readings)==6
        and not report.history_forgetting_reflective
        and report.digest==_digest(replace(report,digest=""))
        and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST)
    )


def self_check(*,freeze_digest:bool=True)->Work281Report:
    report=build_work281_report()
    if not verify_work281_report(report,freeze_digest=freeze_digest): raise AssertionError("Work-281 solution topology failed")
    return report


if __name__=="__main__": print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
