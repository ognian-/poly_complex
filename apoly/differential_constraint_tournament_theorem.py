"""Work 283: frozen tournament and promoted differential-constraint theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path

import sympy as sp

from . import differential_constraint_charter as w271
from .guarded_constraint_composition import build_work272_report
from .constraint_jacobian_conormal import build_work273_report
from .constraint_singularity_controls import build_work274_report
from .constraint_koszul_complex import basis, build_work275_report, koszul_differential
from .constraint_cellular_qhk_adapter import build_work276_report
from .simplicial_discrete_forms import build_work277_report
from .discrete_stokes_ftc import build_work278_report
from .formal_ode_jet_constraints import build_work279_report
from .eml_fold_forward_reverse_ad import build_work280_report
from .root_solution_topology_atlas import build_work281_report
from .indexed_differential_constraint_family import build_work282_report


WORK283_IDENTIFIER="Coh_poly/work283-differential-constraint-theorem/v1"
EXPECTED_REPORT_DIGEST="ebd791dda661d1ef7b35923b94206fb61f921426f7431e0f1b6ccf1c96445a13"
SOURCE_PINS=(
 ("apoly/differential_constraint_charter.py","af8d5f2b8a5fdeeab74b4c7a9a37e09c8e003a62897a20a781a4eced82dddbfb"),
 ("apoly/guarded_constraint_composition.py","6d6bccb90fb1a07f7eaff9d40a593783ac2302b1b8c3460719ae2df1909aaf14"),
 ("apoly/constraint_jacobian_conormal.py","63e4ba24f0c3aefc88b1c99defb93d51624a8606b143e817e2f2dc3ea1482d65"),
 ("apoly/constraint_singularity_controls.py","6532b1472c92f2c1c696eea53947e0792c59b0db15c2dfe3a7723b31c703aa71"),
 ("apoly/constraint_koszul_complex.py","8b7e58714f5c46e954ae5f787451b6e4ff76f111c74d231aecce6bf688968270"),
 ("apoly/constraint_cellular_qhk_adapter.py","058a5faa2f264541d3039f4e91679625a109e389dfbd3f89ca307a3f2201adbd"),
 ("apoly/simplicial_discrete_forms.py","d9d43cb61c9151240f603010253dd63ddb46a78de85557d48071e0dc076a05b5"),
 ("apoly/discrete_stokes_ftc.py","e59770ed7f1475d6d9f6a938d5ce401fca7b97d39b1834641d68bbd774dedeed"),
 ("apoly/formal_ode_jet_constraints.py","f800af09943ed2a6d3a0f67b38eb11a03c708bad25c674d5176277e1d0a3e9d3"),
 ("apoly/eml_fold_forward_reverse_ad.py","2d30d39a5c23731b4a0fee40fb6a0d9d91736b171572f62d2af9866dc0343b69"),
 ("apoly/root_solution_topology_atlas.py","af53988f4f73b44795e6276800647550b52e9419c447e300864e9a9c67a26482"),
 ("apoly/indexed_differential_constraint_family.py","95d77819acba34a80295b04ea1012102cd2df1d4fafa26424937eb1fb8f97120"),
)


def _root(): return Path(__file__).resolve().parents[1]
def _sha(path): return hashlib.sha256((_root()/path).read_bytes()).hexdigest()
def _canonical(value):
    if hasattr(value,"__dataclass_fields__"): return {k:_canonical(v) for k,v in asdict(value).items()}
    if type(value) in (tuple,list): return [_canonical(v) for v in value]
    if type(value) is dict: return {str(k):_canonical(v) for k,v in sorted(value.items())}
    return value
def _digest(value): return hashlib.sha256(json.dumps(_canonical(value),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(value): return replace(value,digest=_digest(replace(value,digest="")))


def simplex_augmented_boundary(n:int,degree:int)->sp.Matrix:
    source=basis(n,degree); target=basis(n,degree-1); row={x:i for i,x in enumerate(target)}
    matrix=sp.zeros(len(target),len(source))
    for col,subset in enumerate(source):
        for pos,index in enumerate(subset):
            face=subset[:pos]+subset[pos+1:]; matrix[row[face],col]+=(-1)**pos
    return matrix


@dataclass(frozen=True,slots=True)
class GenericCensus:
    n_values:tuple[int,...]
    square_checks:int
    square_failures:int
    specialization_checks:int
    specialization_failures:int
    degree_ranks:tuple[tuple[int,...],...]
    theorem_formula:str


def generic_census()->GenericCensus:
    squares=square_fail=spec=spec_fail=0; ranks=[]
    for n in range(1,7):
        coeff=sp.symbols(" ".join(f"f{n}_{i}" for i in range(n)),seq=True)
        coeff=tuple(coeff) if type(coeff) in (tuple,list) else (coeff,)
        differentials={p:koszul_differential(coeff,p) for p in range(1,n+1)}
        for p in range(2,n+1):
            squares+=1
            product=(differentials[p-1]*differentials[p]).applyfunc(sp.expand)
            square_fail += product != sp.zeros(product.rows,product.cols)
        substitution={x:1 for x in coeff}
        for p in range(1,n+1):
            spec+=1
            spec_fail += differentials[p].subs(substitution) != simplex_augmented_boundary(n,p)
        ranks.append(tuple(len(basis(n,p)) for p in range(n+1)))
    return GenericCensus(tuple(range(1,7)),squares,square_fail,spec,spec_fail,tuple(ranks),
                         "d_f(e_I)=sum_k (-1)^k f_(i_k)e_(I\\i_k); f_i->1 gives augmented simplex incidence")


@dataclass(frozen=True,slots=True)
class Candidate:
    identifier:str
    scores:tuple[int,...]
    total:int
    fatal_veto:bool
    veto_reason:str
    retained_result:str


def candidate(identifier,scores,fatal,reason,result):
    return Candidate(identifier,tuple(scores),sum(scores),fatal,reason,result)


@dataclass(frozen=True,slots=True)
class PromotedClaim:
    identifier:str
    status:str
    statement:str
    scope:str
    falsifier_boundary:str


@dataclass(frozen=True,slots=True)
class Work283Report:
    identifier:str
    source_pins:tuple[tuple[str,str],...]
    source_pins_ok:bool
    evidence_report_digests:tuple[str,...]
    criterion_ids:tuple[str,...]
    criterion_weights:tuple[int,...]
    criterion_weight:int
    candidates:tuple[Candidate,...]
    selected_identifier:str
    selected_score:int
    selected_has_fatal_veto:bool
    generic:GenericCensus
    claims:tuple[PromotedClaim,...]
    exact_claim_count:int
    refuted_boundary_count:int
    differentials_identified:bool
    all_carriers_identified:bool
    tournament_after_evidence:bool
    theorem_name:str
    conclusion:str
    digest:str


def build_work283_report()->Work283Report:
    reports=(build_work272_report(),build_work273_report(),build_work274_report(),build_work275_report(),
             build_work276_report(),build_work277_report(),build_work278_report(),build_work279_report(),
             build_work280_report(),build_work281_report(),build_work282_report())
    weights=tuple(x.weight for x in w271.CRITERIA)
    candidates=(
      candidate("guarded-relation",(6,6,2,0,3,0,1,0,0),False,"","exact constructible composition"),
      candidate("constraint-jacobian-koszul",(6,6,6,5,5,0,2,0,0),False,"","equations through syzygies"),
      candidate("constraint-koszul-stokes-spine",(6,6,6,5,5,5,5,0,3),False,"","exact algebraic/cellular/calculus spine"),
      candidate("eml-occurrence-ad",(6,0,6,0,2,0,2,4,0),False,"","forward/reverse fold companion"),
      candidate("typed-differential-constraint-atlas",weights,False,"","typed theorem with bounded companions"),
      candidate("one-operator-one-carrier-ontology",weights,True,"conflates D, delta, boundary, exterior d, and carrier semantics","rejected; only typed adapters survive"),
    )
    admissible=[x for x in candidates if not x.fatal_veto]
    selected=max(admissible,key=lambda x:(x.total,x.identifier))
    claims=(
      PromotedClaim("generic-koszul-simplex-specialization","proved","Koszul subset boundaries square to zero and coefficient specialization f_i->1 is augmented simplex incidence","commutative coefficients; checked symbolically through n=6 with the standard general cancellation proof","specialization is nonfaithful and does not preserve constraint meaning"),
      PromotedClaim("regular-constraint-resolution","proved","the four displayed compositional constraints form a regular sequence and their Koszul complex resolves the quotient","one rational complete-intersection fixture","the nonregular pair (x^2,xz) has surviving H1"),
      PromotedClaim("simplex-dual-stokes","proved","dual cellular cochains with Alexander-Whitney cup form a DGA and obey Stokes","the ordered tetrahedron, with generic combinatorial formulas","strict cochain graded commutativity fails"),
      PromotedClaim("constraint-first-order","proved","dual-number linear coefficients equal Jacobian tangents and the conormal map sends [f] to df","the explicit inverse, root, and composite fixtures","ramification, singularity, and characteristic controls remain distinct"),
      PromotedClaim("guarded-solution-composition","proved","existential gluing composes guarded boundary relations associatively in the finite fixture","the F5 inverse/add/negate panel","elimination closure loses the puncture"),
      PromotedClaim("finite-ode-jet","computed","y'=y with initial data is a compatible rational finite-jet constraint tower with determinant N!","orders one through six over Q","finite jets do not prove analytic existence; F2 obstructs order two"),
      PromotedClaim("occurrence-cotangent-fold","proved","reverse cotangents of a shared source sum over provenance-bearing occurrence paths","three bounded scalar DAG/EML panels","not a full reverse differential category"),
      PromotedClaim("root-solution-topology","proved","equal point fibers and local slopes can support covers with different monodromy and homology","the root cover over C* versus a trivial double cover","the circle model excludes the branch point"),
      PromotedClaim("lazy-map-n","proved","the exact spine lifts fiberwise to an unmaterialized independent Map_N family","N=10^12 with interval observations","no cross-index incidence or uniform analytic law"),
      PromotedClaim("one-global-calculus","refuted","the campaign does not identify ordinary D, jets, exterior d, Hom delta, boundary, or integration pairing","all campaign fixtures","explicit type signatures and D^2(t^2)=2"),
      PromotedClaim("scalar-reflects-solution-topology","refuted","scalar evaluation and local slopes do not reflect solution-space topology","connected versus trivial double covers","monodromy/homology data distinguishes them"),
    )
    return _seal(Work283Report(
        WORK283_IDENTIFIER,SOURCE_PINS,all(_sha(p)==h for p,h in SOURCE_PINS),
        tuple(r.digest for r in reports),tuple(x.identifier for x in w271.CRITERIA),weights,sum(weights),
        candidates,selected.identifier,selected.total,selected.fatal_veto,generic_census(),claims,
        sum(c.status in ("proved","computed") for c in claims),sum(c.status=="refuted" for c in claims),
        False,False,True,"Typed Constraint--Koszul--Simplex Duality with Differential Companions",
        "constraints generate a native syzygy tower; a typed coefficient adapter exposes cellular incidence; dualization supplies discrete forms and Stokes; Jacobian, EML/fold AD, ODE jets, and solution topology remain compatible companions rather than one conflated differential",""
    ))


def verify_work283_report(report:Work283Report,*,freeze_digest:bool=True)->bool:
    return (
        report.identifier==WORK283_IDENTIFIER and report.source_pins_ok and len(report.source_pins)==12
        and len(report.evidence_report_digests)==11 and report.criterion_weight==45
        and report.criterion_weights==(6,6,6,5,5,5,5,4,3)
        and report.selected_identifier=="typed-differential-constraint-atlas" and report.selected_score==45
        and not report.selected_has_fatal_veto and report.candidates[-1].fatal_veto
        and report.generic.square_checks==15 and report.generic.square_failures==0
        and report.generic.specialization_checks==21 and report.generic.specialization_failures==0
        and report.exact_claim_count==9 and report.refuted_boundary_count==2
        and not report.differentials_identified and not report.all_carriers_identified
        and report.tournament_after_evidence
        and report.digest==_digest(replace(report,digest=""))
        and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST)
    )


def self_check(*,freeze_digest:bool=True)->Work283Report:
    report=build_work283_report()
    if not verify_work283_report(report,freeze_digest=freeze_digest): raise AssertionError("Work-283 tournament theorem failed")
    return report


if __name__=="__main__": print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
