"""Work 289: bounded two-stratum root local-system data.

This is an explicit nearby/branch stalk calculation.  It intentionally does
not assert a general constructible-sheaf theorem.
"""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from fractions import Fraction
import hashlib,json
import sympy as sp

WORK289_IDENTIFIER="Coh_poly/work289-constructible-root-local-system/v1"
EXPECTED_REPORT_DIGEST="8e25aedea770cebfd891a52c4fc571eccc8e79a60b97547a4519458059958abd"

def _canonical(v):
    if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
    if isinstance(v,Fraction):return [v.numerator,v.denominator]
    if type(v) in (tuple,list):return [_canonical(x) for x in v]
    if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
    return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def _rows(m):return tuple(tuple(Fraction(int(m[i,j])) for j in range(m.cols)) for i in range(m.rows))
def _rank_mod(rows,p):
    a=[[int(x)%p for x in row] for row in rows]; m=len(a); n=len(a[0]) if m else 0
    rank=col=0
    while rank<m and col<n:
        pivot=next((i for i in range(rank,m) if a[i][col]),None)
        if pivot is None:col+=1;continue
        a[rank],a[pivot]=a[pivot],a[rank]
        inv=pow(a[rank][col],-1,p);a[rank]=[(inv*x)%p for x in a[rank]]
        for i in range(m):
            if i!=rank and a[i][col]:
                q=a[i][col];a[i]=[(u-q*v)%p for u,v in zip(a[i],a[rank])]
        rank+=1;col+=1
    return rank

@dataclass(frozen=True,slots=True)
class LocalSystemPanel:
    identifier:str
    rank:int
    monodromy:tuple[tuple[Fraction,...],...]
    differential:tuple[tuple[Fraction,...],...]
    differential_rank_q:int
    h0_q:int
    h1_q:int

@dataclass(frozen=True,slots=True)
class Work289Report:
    identifier:str
    strata:tuple[tuple[str,int],...]
    swap:LocalSystemPanel
    trivial:LocalSystemPanel
    sign:LocalSystemPanel
    invariant_vector:tuple[int,int]
    anti_invariant_vector:tuple[int,int]
    branch_to_nearby_eta:tuple[tuple[Fraction,...],...]
    nearby_to_branch_epsilon:tuple[tuple[Fraction,...],...]
    monodromy_eta_commutes:bool
    epsilon_monodromy_commutes:bool
    epsilon_eta:Fraction
    normalized_retraction:tuple[Fraction,Fraction]
    normalized_split_q:bool
    invariant_dimension_q:int
    coinvariant_dimension_q:int
    exact_four_term_q:bool
    sign_component_branch_rank:int
    char2_swap_rank:int
    char2_swap_homology:tuple[int,int]
    char2_sign_rank:int
    char2_sign_homology:tuple[int,int]
    char2_epsilon_eta:int
    char2_split_exists:bool
    specialization_claim:str
    general_sheaf_theorem_claimed:bool
    controls:tuple[tuple[str,bool],...]
    digest:str

def _panel(identifier,m):
    d=m-sp.eye(m.rows);rank=d.rank();n=m.rows
    return LocalSystemPanel(identifier,n,_rows(m),_rows(d),rank,n-rank,n-rank)

def build_work289_report()->Work289Report:
    swap_m=sp.Matrix([[0,1],[1,0]]);trivial_m=sp.eye(2);sign_m=sp.Matrix([[-1]])
    swap=_panel("connected-root-swap",swap_m);trivial=_panel("trivial-double-cover",trivial_m);sign=_panel("anti-invariant-sign",sign_m)
    d=swap_m-sp.eye(2);eta=sp.Matrix([[1],[1]]);epsilon=sp.Matrix([[1,1]])
    eps_eta=(epsilon*eta)[0]
    exact=(d*eta==sp.zeros(2,1) and epsilon*d==sp.zeros(1,2)
           and eta.rank()==2-d.rank() and d.rank()==2-epsilon.rank())
    swap_rows=[[int(x) for x in row] for row in swap.differential]
    sign_rows=[[int(x) for x in row] for row in sign.differential]
    r2=_rank_mod(swap_rows,2);s2=_rank_mod(sign_rows,2)
    return _seal(Work289Report(
        WORK289_IDENTIFIER,(("nearby-punctured",2),("branch",1)),swap,trivial,sign,
        (1,1),(1,-1),_rows(eta),_rows(epsilon),swap_m*eta==eta,
        epsilon*swap_m==epsilon,Fraction(int(eps_eta)),(Fraction(1,2),Fraction(1,2)),
        sp.Matrix([[sp.Rational(1,2),sp.Rational(1,2)]])*eta==sp.eye(1),
        swap.h0_q,swap.h1_q,exact,0,r2,(2-r2,2-r2),s2,(1-s2,1-s2),
        int(eps_eta)%2,False,
        "eta identifies the branch stalk with monodromy invariants; epsilon descends through coinvariants, and epsilon*eta=2",
        False,
        (("swap-involution",swap_m*swap_m==sp.eye(2)),
         ("eta-invariant",swap_m*eta==eta),
         ("epsilon-coinvariant",epsilon*swap_m==epsilon),
         ("four-term-exact-q",exact),
         ("trivial-control",trivial.h0_q==trivial.h1_q==2),
         ("sign-control",sign.h0_q==sign.h1_q==0),
         ("char2-nonfaithful",s2==0 and int(eps_eta)%2==0)),""))

def verify_work289_report(r:Work289Report,*,freeze_digest:bool=True)->bool:
    return (r.identifier==WORK289_IDENTIFIER and r.strata==(("nearby-punctured",2),("branch",1))
            and (r.swap.h0_q,r.swap.h1_q)==(1,1)
            and (r.trivial.h0_q,r.trivial.h1_q)==(2,2)
            and (r.sign.h0_q,r.sign.h1_q)==(0,0)
            and r.monodromy_eta_commutes and r.epsilon_monodromy_commutes
            and r.epsilon_eta==2 and r.normalized_split_q
            and (r.invariant_dimension_q,r.coinvariant_dimension_q)==(1,1)
            and r.exact_four_term_q and r.sign_component_branch_rank==0
            and r.char2_swap_homology==(1,1) and r.char2_sign_homology==(1,1)
            and r.char2_epsilon_eta==0 and not r.char2_split_exists
            and not r.general_sheaf_theorem_claimed and all(ok for _,ok in r.controls)
            and r.digest==_digest(replace(r,digest=""))
            and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work289Report:
    r=build_work289_report()
    if not verify_work289_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-289 root local system failed")
    return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
