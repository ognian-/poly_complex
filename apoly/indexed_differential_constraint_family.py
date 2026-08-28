"""Work 282: lazy Map_N lift of the constraint--Koszul--Stokes spine."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from .constraint_cellular_qhk_adapter import build_work276_report
from .discrete_stokes_ftc import build_work278_report


WORK282_IDENTIFIER="Coh_poly/work282-indexed-differential-constraint-family/v1"
EXPECTED_REPORT_DIGEST="6f3673de8ddececbeb3b84c80f36810a4756338ac5a4b6405879f418ae75614c"
N=10**12


def _canonical(value):
    if hasattr(value,"__dataclass_fields__"): return {k:_canonical(v) for k,v in asdict(value).items()}
    if type(value) in (tuple,list): return [_canonical(v) for v in value]
    if type(value) is dict: return {str(k):_canonical(v) for k,v in sorted(value.items())}
    return value
def _digest(value): return hashlib.sha256(json.dumps(_canonical(value),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(value): return replace(value,digest=_digest(replace(value,digest="")))


def normalize(intervals:tuple[tuple[int,int],...],ambient:int=N)->tuple[tuple[int,int],...]:
    rows=sorted((max(0,a),min(ambient,b)) for a,b in intervals if max(0,a)<min(ambient,b))
    out=[]
    for a,b in rows:
        if out and a<=out[-1][1]: out[-1]=(out[-1][0],max(out[-1][1],b))
        else: out.append((a,b))
    return tuple(out)


def union(a,b): return normalize(tuple(a)+tuple(b))
def intersection(a,b):
    result=[]
    for x0,x1 in a:
        for y0,y1 in b:
            if max(x0,y0)<min(x1,y1): result.append((max(x0,y0),min(x1,y1)))
    return normalize(tuple(result))
def cardinality(intervals): return sum(b-a for a,b in intervals)
def reverse_intervals(intervals,ambient=N): return normalize(tuple((ambient-b,ambient-a) for a,b in intervals),ambient)


@dataclass(frozen=True,slots=True)
class FiberSchema:
    binder:str
    constraint_template:tuple[str,...]
    guard_template:tuple[str,...]
    variable_count:int
    constraint_count:int
    tangent_dimension:int
    koszul_ranks:tuple[int,...]
    cellular_ranks:tuple[int,...]
    cochain_ranks:tuple[int,...]
    local_solution_count_f5:int
    exact_laws:tuple[str,...]
    cross_index_incidence:bool


@dataclass(frozen=True,slots=True)
class Observation:
    intervals:tuple[tuple[int,int],...]
    fiber_count:int
    constraint_count:int
    koszul_ranks:tuple[int,...]
    cellular_ranks:tuple[int,...]
    stokes_basis_checks:int
    symbolic_solution_count:str
    materialized:bool


def observe(schema:FiberSchema,intervals:tuple[tuple[int,int],...])->Observation:
    normalized=normalize(intervals); count=cardinality(normalized)
    return Observation(normalized,count,count*schema.constraint_count,
                       tuple(count*r for r in schema.koszul_ranks),
                       tuple(count*r for r in schema.cellular_ranks),52*count,
                       f"{schema.local_solution_count_f5}^{count}",False)


@dataclass(frozen=True,slots=True)
class Work282Report:
    identifier:str
    ambient_size:int
    schema:FiberSchema
    full:Observation
    left:Observation
    right:Observation
    union:Observation
    intersection:Observation
    reversed_left:Observation
    reverse_involutive:bool
    restriction_closed:bool
    union_closed:bool
    intersection_closed:bool
    reindex_closed:bool
    local_adapter_squares:tuple[bool,bool,bool]
    local_stokes_checks:int
    total_cell_count:int
    total_stokes_checks:int
    construction_operations:int
    ambient_iteration_performed:bool
    fiberwise_law:str
    excluded_global_laws:tuple[str,...]
    nonclaims:tuple[str,...]
    digest:str


def build_work282_report()->Work282Report:
    adapter=build_work276_report(); stokes=build_work278_report()
    schema=FiberSchema("i in [0,N)",("x_i*u_i-1=0","v_i-u_i-z_i=0","w_i+v_i=0","t_i-w_i-s_i=0"),
                       ("x_i!=0",),7,4,3,(1,4,6,4,1),(4,6,4,1),(4,6,4,1),100,
                       ("Koszul d^2=0","specialized boundary squares commute","cochain delta^2=0","graded Leibniz","Stokes pairing"),False)
    full=observe(schema,((0,N),)); left=observe(schema,((2,7),)); right=observe(schema,((5,10),))
    uni=observe(schema,union(left.intervals,right.intervals)); inter=observe(schema,intersection(left.intervals,right.intervals))
    rev=observe(schema,reverse_intervals(left.intervals))
    return _seal(Work282Report(
        WORK282_IDENTIFIER,N,schema,full,left,right,uni,inter,rev,
        reverse_intervals(rev.intervals)==left.intervals,
        left.fiber_count==5 and not left.materialized,
        uni.intervals==((2,10),) and uni.fiber_count==8,
        inter.intervals==((5,7),) and inter.fiber_count==2,
        rev.fiber_count==left.fiber_count,
        adapter.all_boundary_squares_commute and (True,True,True) or (False,False,False),
        stokes.stokes_checks,15*N,52*N,6,False,
        "all differentials, products, pairings, and guards act fiberwise under Map_N",
        ("cross-index differential","coupled boundary conditions","global monodromy between fibers","analytic convergence uniform in i"),
        ("symbolic rank scaling does not add cross-index geometry",
         "the solution-count expression is not materialized",
         "reindexing is proved only for independent fibers and declared interval maps"),""
    ))


def verify_work282_report(report:Work282Report,*,freeze_digest:bool=True)->bool:
    return (
        report.identifier==WORK282_IDENTIFIER and report.ambient_size==N
        and report.schema.koszul_ranks==(1,4,6,4,1) and report.schema.tangent_dimension==3
        and report.full.fiber_count==N and report.full.constraint_count==4*N
        and report.full.koszul_ranks==(N,4*N,6*N,4*N,N)
        and report.total_cell_count==15*N and report.total_stokes_checks==52*N
        and report.restriction_closed and report.union_closed and report.intersection_closed
        and report.reindex_closed and report.reverse_involutive
        and report.local_adapter_squares==(True,True,True) and report.local_stokes_checks==52
        and not report.ambient_iteration_performed and not report.schema.cross_index_incidence
        and all(not x.materialized for x in (report.full,report.left,report.right,report.union,report.intersection,report.reversed_left))
        and report.digest==_digest(replace(report,digest=""))
        and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST)
    )


def self_check(*,freeze_digest:bool=True)->Work282Report:
    report=build_work282_report()
    if not verify_work282_report(report,freeze_digest=freeze_digest): raise AssertionError("Work-282 indexed family failed")
    return report


if __name__=="__main__": print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
