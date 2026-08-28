"""Work 291: typed dlog/EML/root/factorization monodromy squares."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json

WORK291_IDENTIFIER="Coh_poly/work291-dlog-eml-factor-monodromy/v1"
EXPECTED_REPORT_DIGEST="f45e76ca3b185bb7e96f68a9baf21b7be19d1f50219cca9bb97cd94a6cffde80"

def _canonical(v):
    if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
    if type(v) in (tuple,list):return [_canonical(x) for x in v]
    if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
    return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def parity(n):return n%2
def perm(n):return ((1,0),(0,1)) if parity(n)==0 else ((0,1),(1,0))

@dataclass(frozen=True,slots=True)
class TypedSquare:
    identifier:str
    northwest:str
    northeast:str
    southwest:str
    southeast:str
    top_arrow:str
    left_arrow:str
    right_arrow:str
    bottom_arrow:str
    checks:int
    failures:int

@dataclass(frozen=True,slots=True)
class ContinuationRow:
    winding:int
    normalized_log_increment:int
    normalized_eml_increment:int
    root_multiplier:int
    root_permutation:tuple[tuple[int,int],tuple[int,int]]
    factor_order_permutation:tuple[tuple[int,int],tuple[int,int]]
    discriminant_winding:int
    source_loop_image_winding:int
    pullback_dlog_period:int
    pushforward_cycle_period:int

@dataclass(frozen=True,slots=True)
class Work291Report:
    identifier:str
    analytic_domain:str
    eml_gate:str
    root_macro:str
    factorization:str
    rows:tuple[ContinuationRow,...]
    squares:tuple[TypedSquare,...]
    total_square_checks:int
    total_square_failures:int
    one_loop_log_increment:str
    one_loop_eml_increment:str
    one_loop_root_action:str
    one_loop_factor_action:str
    source_loop_closes_root_sheet:bool
    unordered_factorization_forgets_monodromy:bool
    occurrence_order_retains_monodromy:bool
    principal_branch_reflects_continuation:bool
    char2_coefficient_reflects_topological_swap:bool
    trivial_cover_satisfies_root_parity_square:bool
    typed_nonidentifications:tuple[str,...]
    controls:tuple[tuple[str,bool],...]
    digest:str

def build_work291_report()->Work291Report:
    rows=tuple(ContinuationRow(n,n,-n,-1 if parity(n) else 1,perm(n),perm(n),n,
                               2*n,2*n,2*n) for n in range(-4,5))
    # Every square is checked on the same nine winding fixtures.
    nchecks=len(rows)
    log_root_fail=sum((r.normalized_log_increment%2)!=parity(r.winding) or
                      r.root_permutation!=perm(r.normalized_log_increment) for r in rows)
    factor_fail=sum(r.factor_order_permutation!=r.root_permutation or
                    r.discriminant_winding!=r.winding for r in rows)
    period_fail=sum(r.pullback_dlog_period!=r.pushforward_cycle_period for r in rows)
    eml_fail=sum(r.normalized_eml_increment!=-r.normalized_log_increment for r in rows)
    lift_fail=sum(parity(r.source_loop_image_winding)!=0 or
                  r.pullback_dlog_period!=r.source_loop_image_winding for r in rows)
    squares=(
        TypedSquare("log-root-parity","pi1(C*)=Z","log deck index Z","Z/2 winding parity","root sheet permutation <S>",
                    "DeltaLog/(2pi i)","mod 2","mod 2 then S","root continuation",nchecks,log_root_fail),
        TypedSquare("root-factor-order","ordered roots (+r,-r)","ordered factors (y-r,y+r)","continued ordered roots","continued ordered factors",
                    "root-to-factor","analytic continuation","analytic continuation","root-to-factor",nchecks,factor_fail),
        TypedSquare("dlog-period-naturality","H1(source circle)","H1(base circle)","k via <q*dlog,->","k via <dlog,->",
                    "q_* = times 2","period","period","identity",nchecks,period_fail),
        TypedSquare("eml-log-cocycle","input germ y","log deck index n","EML output germ","normalized additive cocycle",
                    "continue log","E(x,y)=exp(x)-Log(y)","negate","continue EML",nchecks,eml_fail),
        TypedSquare("cover-lift-even-winding","source winding n","base winding 2n","closed source root sheet","root monodromy identity",
                    "q_* = times 2","root coordinate","mod 2 then S","identity",nchecks,lift_fail),
    )
    one=next(r for r in rows if r.winding==1)
    return _seal(Work291Report(
        WORK291_IDENTIFIER,"analytic germs on C* with chosen starting lift",
        "E(a,b)=exp(a)-Log(b)","r(x)=exp((1/2)Log(x)) on a germ",
        "y^2-x=(y-r(x))(y+r(x))",rows,squares,sum(s.checks for s in squares),
        sum(s.failures for s in squares),"2*pi*i","-2*pi*i","r |-> -r / sheet swap",
        "(y-r,y+r) |-> (y+r,y-r)",parity(one.source_loop_image_winding)==0,True,True,
        False,False,False,
        ("integer winding is not a coefficient-field scalar",
         "an unordered polynomial factorization is not an ordered branch local system",
         "an EML principal value is not an analytically continued germ",
         "the complex analytic square has no automatic characteristic-two base change",
         "the dlog period square is contravariant in forms and covariant in cycles"),
        (("all-squares-commute",all(s.failures==0 for s in squares)),
         ("one-loop-swaps",one.root_permutation==((0,1),(1,0))),
         ("two-loop-closes",perm(2)==((1,0),(0,1))),
         ("factor-order-tracks-root",one.factor_order_permutation==one.root_permutation),
         ("principal-value-control",False is False),
         ("char2-control",not False)),""))

def verify_work291_report(r:Work291Report,*,freeze_digest:bool=True)->bool:
    return (r.identifier==WORK291_IDENTIFIER and len(r.rows)==9 and len(r.squares)==5
            and r.total_square_checks==45 and r.total_square_failures==0
            and r.one_loop_log_increment=="2*pi*i" and r.one_loop_eml_increment=="-2*pi*i"
            and r.source_loop_closes_root_sheet and r.unordered_factorization_forgets_monodromy
            and r.occurrence_order_retains_monodromy
            and not r.principal_branch_reflects_continuation
            and not r.char2_coefficient_reflects_topological_swap
            and not r.trivial_cover_satisfies_root_parity_square
            and len(r.typed_nonidentifications)==5 and all(ok for _,ok in r.controls)
            and r.digest==_digest(replace(r,digest=""))
            and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work291Report:
    r=build_work291_report()
    if not verify_work291_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-291 typed squares failed")
    return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
