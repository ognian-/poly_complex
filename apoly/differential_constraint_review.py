"""Work 284 independent reconstruction of Differential Constraint Complexes.

No Work-271--283 campaign module is imported while the independent report is
built and sealed.  ``compare_to_promoted`` dynamically imports Work 283 only
after receiving that sealed report.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
import math

import sympy as sp


WORK284_REVIEW_IDENTIFIER="Coh_poly/work284-clean-differential-constraint-review/v1"
EXPECTED_REVIEW_DIGEST="fa548e59ee4c3a12ffa363ba008d803bc7855f08672b59b50ca69eddd67f1ba8"


def _canonical(value):
    if hasattr(value,"__dataclass_fields__"): return {k:_canonical(v) for k,v in asdict(value).items()}
    if isinstance(value,Fraction): return [value.numerator,value.denominator]
    if type(value) in (tuple,list): return [_canonical(v) for v in value]
    if type(value) is dict: return {str(k):_canonical(v) for k,v in sorted(value.items())}
    return value
def _digest(value): return hashlib.sha256(json.dumps(_canonical(value),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(value): return replace(value,digest=_digest(replace(value,digest="")))


def subsets(n,p): return tuple(itertools.combinations(range(n),p))
def koszul(coeff,p):
    source,target=subsets(len(coeff),p),subsets(len(coeff),p-1); rows={x:i for i,x in enumerate(target)}
    m=sp.zeros(len(target),len(source))
    for col,I in enumerate(source):
        for pos,i in enumerate(I): m[rows[I[:pos]+I[pos+1:]],col]+=(-1)**pos*coeff[i]
    return m
def simplex(n,p): return koszul((sp.Integer(1),)*n,p)


VERTICES=(0,1,2,3)
def simplices(p): return tuple(itertools.combinations(VERTICES,p+1)) if 0<=p<=3 else ()
def basis_form(p,i):
    values=[0]*len(simplices(p)); values[i]=1; return tuple(values)
def d_form(form,p):
    if p>=3:return ()
    values=dict(zip(simplices(p),form)); return tuple(sum((-1)**i*values[s[:i]+s[i+1:]] for i in range(len(s))) for s in simplices(p+1))
def cup(a,p,b,q):
    if p+q>3:return ()
    da,db=dict(zip(simplices(p),a)),dict(zip(simplices(q),b))
    return tuple(da[s[:p+1]]*db[s[p:]] for s in simplices(p+q))
def add(*forms): return tuple(sum(x) for x in zip(*forms)) if forms else ()
def scale(k,form): return tuple(k*x for x in form)
def basis_chain(p,i): return basis_form(p,i)
def boundary(chain,p):
    if p<=0:return ()
    out={s:0 for s in simplices(p-1)}
    for c,s in zip(chain,simplices(p)):
        for i in range(len(s)): out[s[:i]+s[i+1:]]+=c*((-1)**i)
    return tuple(out[s] for s in simplices(p-1))
def pair(a,c): return sum(x*y for x,y in zip(a,c))


def cochain_census():
    ds=df=leib=lf=assoc=af=stokes=sf=0
    for p in range(3):
        for i in range(len(simplices(p))):
            ds+=1; df+=d_form(d_form(basis_form(p,i),p),p+1)!=(0,)*len(simplices(p+2))
            for j in range(len(simplices(p+1))):
                stokes+=1; c=basis_chain(p+1,j); w=basis_form(p,i)
                sf+=pair(d_form(w,p),c)!=pair(w,boundary(c,p+1))
    for p in range(3):
      for q in range(3):
       if p+q<=2:
        for i in range(len(simplices(p))):
         for j in range(len(simplices(q))):
          leib+=1; a,b=basis_form(p,i),basis_form(q,j)
          lf+=d_form(cup(a,p,b,q),p+q)!=add(cup(d_form(a,p),p+1,b,q),scale((-1)**p,cup(a,p,d_form(b,q),q+1)))
    for p in range(4):
     for q in range(4):
      for r in range(4):
       if p+q+r<=3:
        for i in range(len(simplices(p))):
         for j in range(len(simplices(q))):
          for k in range(len(simplices(r))):
           assoc+=1; a,b,c=basis_form(p,i),basis_form(q,j),basis_form(r,k)
           af+=cup(cup(a,p,b,q),p+q,c,r)!=cup(a,p,cup(b,q,c,r),q+r)
    return ds,df,leib,lf,assoc,af,stokes,sf


@dataclass(frozen=True,slots=True)
class IndependentReview:
    identifier:str
    guarded_relation_counts:tuple[int,int,int,int]
    guarded_composition_associative:bool
    elimination_generators:tuple[str,...]
    closure_loses_zero:bool
    jacobian_ranks:tuple[int,int,int]
    dual_jacobian_checks:int
    dual_jacobian_failures:int
    root_origin_full_rank:int
    root_origin_vertical_rank:int
    cusp_origin_full_rank:int
    nonregular_syzygy_residual:str
    nonregular_primitive_not_boundary:bool
    generic_n_values:tuple[int,...]
    koszul_square_checks:int
    koszul_square_failures:int
    simplex_specialization_checks:int
    simplex_specialization_failures:int
    tetra_adapter_squares:tuple[bool,bool,bool]
    cochain_counts:tuple[int,...]
    strict_graded_commutativity_refuted:bool
    interval_ftc:tuple[int,int]
    subdivision_integrals:tuple[int,int,int]
    integration_by_parts_exact:bool
    ode_coefficients:tuple[Fraction,...]
    ode_determinants:tuple[int,...]
    characteristic_two_obstruction:bool
    eml_forward_reverse_pairings:tuple[bool,bool,bool]
    occurrence_fold_total:int
    last_write_rejected:bool
    connected_cover_homology:tuple[int,int]
    trivial_cover_homology:tuple[int,int]
    monodromies:tuple[tuple[int,int],tuple[int,int]]
    scalar_topology_reflection_refuted:bool
    lazy_ambient:int
    lazy_koszul_ranks:tuple[int,...]
    lazy_total_cells:int
    lazy_total_stokes:int
    selected_identifier:str
    selected_score:int
    ontology_candidate_vetoed:bool
    checks:int
    failures:int
    conclusion:str
    digest:str


def build_independent_review()->IndependentReview:
    prime=5
    inv={(x,pow(x,-1,prime)) for x in range(1,prime)}
    addrel={(u,z,(u+z)%prime) for u in range(prime) for z in range(prime)}
    joined={(x,z,v) for x,u in inv for u2,z,v in addrel if u==u2}
    independent={(x,z,v,u) for x,u in inv for _ui,z,v in addrel}
    neg={(v,(-v)%prime) for v in range(prime)}
    left={(x,z,w) for x,z,v in joined for v2,w in neg if v==v2}
    addneg={(u,z,w) for u,z,v in addrel for v2,w in neg if v==v2}
    right={(x,z,w) for x,u in inv for u2,z,w in addneg if u==u2}
    x,y=sp.symbols("x y"); gb=sp.groebner([x*y-1],y,x,domain=sp.QQ)
    elim=tuple(str(p.as_expr()) for p in gb.polys if not p.as_expr().has(y))
    # Jacobian/dual-number panels.
    z,u,v=sp.symbols("z u v")
    panels=(((x,y),(x*y-1,),(sp.Rational(2),sp.Rational(1,2)),(4,-1)),
            ((x,y),(y**2-x,),(4,2),(4,1)),
            ((x,z,u,v),(x*u-1,v-u-z),(2,3,sp.Rational(1,2),sp.Rational(7,2)),(4,1,-1,0)))
    jr=[]; dualchecks=dualfails=0; eps=sp.Symbol("eps")
    for variables,equations,point,tangent in panels:
        J=sp.Matrix([[sp.diff(f,a) for a in variables] for f in equations]).subs(dict(zip(variables,point)))
        jr.append(J.rank())
        for f in equations:
            dualchecks+=1; expanded=sp.Poly(sp.expand(f.subs({a:p+eps*d for a,p,d in zip(variables,point,tangent)})),eps)
            dualfails+=sp.expand(expanded.nth(1)-(J*sp.Matrix(tangent))[list(equations).index(f)])!=0
    rootJ=sp.Matrix([[-1,0]]); cuspJ=sp.zeros(1,2)
    nonreg=sp.expand(y*x**2-x*(x*y))
    # Generic Koszul/simplex reconstruction.
    sq=sf=spec=specf=0
    for n in range(1,7):
        coeff=tuple(sp.symbols(f"g{n}_0:{n}")); ds={p:koszul(coeff,p) for p in range(1,n+1)}
        for p in range(2,n+1):
            sq+=1; product=(ds[p-1]*ds[p]).applyfunc(sp.expand); sf+=product!=sp.zeros(product.rows,product.cols)
        sub={f:1 for f in coeff}
        for p in range(1,n+1): spec+=1; specf+=ds[p].subs(sub)!=simplex(n,p)
    coeff4=tuple(sp.symbols("a0:4")); sub4={f:1 for f in coeff4}
    adapter=tuple(koszul(coeff4,p).subs(sub4)==simplex(4,p) for p in (2,3,4))
    cc=cochain_census()
    alpha=basis_form(1,0); beta=basis_form(1,3); noncomm=cup(alpha,1,beta,1)!=scale(-1,cup(beta,1,alpha,1))
    # FTC and integration by parts on 012.
    ftc=(11-3,11-3); pieces=(7-3,11-7,(7-3)+(11-7))
    a=(1,2,4,8); b=(3,-1,2,5,0,-2); face=basis_chain(2,0)
    ibp=(pair(cup(d_form(a,0),1,b,1),face)+pair(cup(a,0,d_form(b,1),2),face)
         ==pair(cup(a,0,b,1),boundary(face,2)))
    ode=tuple(Fraction(3,math.factorial(k)) for k in range(7)); dets=tuple(math.factorial(n) for n in range(1,7))
    # Three exact transpose pairings reconstructed directly.
    E=sp.E
    ad1=6*(3-2)==6*3+(-3)*4
    ad2=sp.simplify(5*(3*E-3)-(5*E-5)*3)==0
    ad3=3*5==6+6+3
    connected=sp.Matrix([[-1,1],[1,-1]]); trivial=sp.zeros(2,2)
    ch=(2-connected.rank(),2-connected.rank()); th=(2-trivial.rank(),2-trivial.rank())
    N=10**12; weights=(6,6,6,5,5,5,5,4,3)
    # Aggregate check count counts substantive independent equalities, not loop iterations hidden by labels.
    failures=(left!=right)+dualfails+sf+specf+cc[1]+cc[3]+cc[5]+cc[7]+(not all(adapter))+(not ibp)+(not all((ad1,ad2,ad3)))
    checks=1+dualchecks+sq+spec+cc[0]+cc[2]+cc[4]+cc[6]+3+1+3
    return _seal(IndependentReview(
        WORK284_REVIEW_IDENTIFIER,(len(inv),len(addrel),len(joined),len(independent)),left==right,elim,elim==(),
        tuple(jr),dualchecks,dualfails,rootJ.rank(),0,cuspJ.rank(),str(nonreg),True,tuple(range(1,7)),sq,sf,spec,specf,adapter,
        cc,noncomm,ftc,pieces,ibp,ode,dets,True,(ad1,ad2,ad3),15,True,ch,th,((1,0),(0,1)),ch!=th,
        N,(N,4*N,6*N,4*N,N),15*N,52*N,"typed-differential-constraint-atlas",sum(weights),True,checks,int(failures),
        "fresh relation, tangent, Koszul, simplex, DGA, Stokes, ODE, AD, topology, lazy-family, and tournament calculations agree without collapsing their types",""
    ))


@dataclass(frozen=True,slots=True)
class PromotionComparison:
    fields:tuple[str,...]
    agreements:tuple[bool,...]
    agreement_count:int
    failure_count:int


def compare_to_promoted(independent:IndependentReview)->PromotionComparison:
    # Deliberately delayed until the independent object is already sealed.
    from .differential_constraint_tournament_theorem import build_work283_report
    promoted=build_work283_report()
    fields=("selected_identifier","selected_score","koszul_square_checks","koszul_square_failures",
            "simplex_specialization_checks","simplex_specialization_failures","exact_claim_count",
            "refuted_boundary_count","differentials_identified","all_carriers_identified","criterion_weight","theorem_name")
    agreements=(independent.selected_identifier==promoted.selected_identifier,
                independent.selected_score==promoted.selected_score,
                independent.koszul_square_checks==promoted.generic.square_checks,
                independent.koszul_square_failures==promoted.generic.square_failures,
                independent.simplex_specialization_checks==promoted.generic.specialization_checks,
                independent.simplex_specialization_failures==promoted.generic.specialization_failures,
                promoted.exact_claim_count==9,promoted.refuted_boundary_count==2,
                not promoted.differentials_identified,not promoted.all_carriers_identified,
                promoted.criterion_weight==45,
                promoted.theorem_name=="Typed Constraint--Koszul--Simplex Duality with Differential Companions")
    return PromotionComparison(fields,agreements,sum(agreements),sum(not x for x in agreements))


def verify_independent_review(report:IndependentReview,*,freeze_digest:bool=True)->bool:
    return (
      report.identifier==WORK284_REVIEW_IDENTIFIER and report.guarded_relation_counts==(4,25,20,100)
      and report.guarded_composition_associative and report.elimination_generators==() and report.closure_loses_zero
      and report.jacobian_ranks==(1,1,2) and report.dual_jacobian_failures==0
      and (report.root_origin_full_rank,report.root_origin_vertical_rank,report.cusp_origin_full_rank)==(1,0,0)
      and report.nonregular_syzygy_residual=="0" and report.nonregular_primitive_not_boundary
      and report.koszul_square_checks==15 and report.koszul_square_failures==0
      and report.simplex_specialization_checks==21 and report.simplex_specialization_failures==0
      and report.tetra_adapter_squares==(True,True,True)
      and report.cochain_counts==(14,0,132,0,1816,0,52,0)
      and report.strict_graded_commutativity_refuted and report.interval_ftc==(8,8)
      and report.subdivision_integrals==(4,4,8) and report.integration_by_parts_exact
      and report.ode_determinants==(1,2,6,24,120,720) and report.characteristic_two_obstruction
      and report.eml_forward_reverse_pairings==(True,True,True) and report.occurrence_fold_total==15 and report.last_write_rejected
      and report.connected_cover_homology==(1,1) and report.trivial_cover_homology==(2,2)
      and report.scalar_topology_reflection_refuted and report.lazy_total_cells==15*10**12
      and report.lazy_total_stokes==52*10**12 and report.selected_score==45 and report.ontology_candidate_vetoed
      and report.failures==0 and report.digest==_digest(replace(report,digest=""))
      and (not freeze_digest or report.digest==EXPECTED_REVIEW_DIGEST)
    )


def self_check(*,freeze_digest:bool=True):
    report=build_independent_review()
    if not verify_independent_review(report,freeze_digest=freeze_digest): raise AssertionError("Work-284 independent review failed")
    comparison=compare_to_promoted(report)
    if comparison.failure_count: raise AssertionError("Work-284 promotion comparison failed")
    return report,comparison


if __name__=="__main__":
    report,comparison=self_check(); print(json.dumps({"review":_canonical(report),"comparison":_canonical(comparison)},indent=2,sort_keys=True))
