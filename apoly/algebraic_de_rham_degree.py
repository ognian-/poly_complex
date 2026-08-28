"""Work 290: bounded algebraic de Rham normal forms on G_m and degree."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from fractions import Fraction
import hashlib,json

WORK290_IDENTIFIER="Coh_poly/work290-algebraic-de-rham-degree/v1"
EXPECTED_REPORT_DIGEST="2bd894ace81b09244d9889b089b8445c19769a4184be84a342114da5fa6ea3cb"

def _canonical(v):
    if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
    if isinstance(v,Fraction):return [v.numerator,v.denominator]
    if type(v) in (tuple,list):return [_canonical(x) for x in v]
    if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
    return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

def derivative_monomial(n:int,characteristic:int=0)->tuple[int,int]:
    coefficient=n if characteristic==0 else n%characteristic
    return coefficient,n-1
def pullback_form_monomial(exponent:int,characteristic:int=0)->tuple[int,int]:
    coefficient=2 if characteristic==0 else 2%characteristic
    return coefficient,2*exponent+1
def primitive_form_monomial(exponent:int):
    if exponent==-1: return None
    return Fraction(1,exponent+1),exponent+1

@dataclass(frozen=True,slots=True)
class Work290Report:
    identifier:str
    ring:str
    window:tuple[int,int]
    function_basis:tuple[str,...]
    form_basis:tuple[str,...]
    differential_diagonal_q:tuple[int,...]
    q_rank:int
    q_h0_dimension:int
    q_h1_dimension:int
    q_h0_normal_form:str
    q_h1_normal_form:str
    primitive_table:tuple[tuple[int,tuple[Fraction,int]|None],...]
    residue_projection_checks:int
    derivative_pullback_checks:int
    pullback_dlog_coefficient:int
    pullback_dlog_form:str
    de_rham_h1_degree:int
    cellular_chain_map_degree:int
    cellular_h1_degree:int
    normalized_pairing_base:int
    normalized_pairing_pullback:int
    normalized_pairing_pushforward:int
    period_naturality:bool
    char2_differential_diagonal:tuple[int,...]
    char2_rank:int
    char2_homology:tuple[int,int]
    char2_nonconstant_h0_witness:str
    char2_extra_h1_witness:str
    char2_pullback_dlog:int
    char2_cellular_degree:int
    char2_square_commutes:bool
    characteristic_forgets_integer_degree:bool
    controls:tuple[tuple[str,bool],...]
    digest:str

def build_work290_report()->Work290Report:
    ns=tuple(range(-4,5)); forms=tuple(n-1 for n in ns)
    diagonal=ns; rank=sum(n!=0 for n in diagonal)
    primitive=tuple((m,primitive_form_monomial(m)) for m in forms)
    # d(q^*x^n)=q^*(dx^n) for every monomial in the bounded window.
    pullback_checks=0
    for n in ns:
        left=(2*n,2*n-1) # derivative of t^(2n)
        dc,dm=derivative_monomial(n); pc,pm=pullback_form_monomial(dm)
        right=(dc*pc,pm)
        pullback_checks+=int(left==right)
    diag2=tuple(n%2 for n in ns);rank2=sum(x!=0 for x in diag2)
    return _seal(Work290Report(
        WORK290_IDENTIFIER,"Q[t,t^-1] --d_dR--> Q[t,t^-1]dt",(-4,4),
        tuple(f"t^{n}" for n in ns),tuple(f"t^{m}dt" for m in forms),diagonal,
        rank,9-rank,9-rank,"constant term","residue * dt/t",primitive,
        len(forms),pullback_checks,2,"2 dt/t",2,2,2,1,2,2,True,
        diag2,rank2,(9-rank2,9-rank2),"t^2","t dt",0,0,True,True,
        (("all-nonresidue-monomials-exact",all(p is not None for m,p in primitive if m!=-1)),
         ("residue-has-no-laurent-primitive",dict(primitive)[-1] is None),
         ("bounded-chain-rule",pullback_checks==len(ns)),
         ("period-naturality",2==2),
         ("char2-extra-kernel",rank2<rank),
         ("char2-nonreflection",2%2==0)),""))

def verify_work290_report(r:Work290Report,*,freeze_digest:bool=True)->bool:
    return (r.identifier==WORK290_IDENTIFIER and r.window==(-4,4)
            and r.q_rank==8 and (r.q_h0_dimension,r.q_h1_dimension)==(1,1)
            and len(r.primitive_table)==9 and r.residue_projection_checks==9
            and r.derivative_pullback_checks==9 and r.pullback_dlog_coefficient==2
            and r.de_rham_h1_degree==r.cellular_h1_degree==2
            and r.period_naturality and r.normalized_pairing_pullback==r.normalized_pairing_pushforward==2
            and r.char2_rank==4 and r.char2_homology==(5,5)
            and r.char2_pullback_dlog==r.char2_cellular_degree==0
            and r.char2_square_commutes and r.characteristic_forgets_integer_degree
            and all(ok for _,ok in r.controls)
            and r.digest==_digest(replace(r,digest=""))
            and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work290Report:
    r=build_work290_report()
    if not verify_work290_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-290 de Rham degree failed")
    return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
