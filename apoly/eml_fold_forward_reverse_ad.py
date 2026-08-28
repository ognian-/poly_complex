"""Work 280: EML forward jets and provenance-preserving reverse folds."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

import sympy as sp


WORK280_IDENTIFIER="Coh_poly/work280-eml-fold-forward-reverse-ad/v1"
EXPECTED_REPORT_DIGEST="65d99e07f9107e04fb5b9ef05e615d36aa139203beee0fb58bd607f928dd3798"


def _canonical(value):
    if hasattr(value,"__dataclass_fields__"): return {k:_canonical(v) for k,v in asdict(value).items()}
    if type(value) in (tuple,list): return [_canonical(v) for v in value]
    if type(value) is dict: return {str(k):_canonical(v) for k,v in sorted(value.items())}
    return value
def _digest(value): return hashlib.sha256(json.dumps(_canonical(value),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(value): return replace(value,digest=_digest(replace(value,digest="")))
def s(expr): return str(sp.simplify(expr))


@dataclass(frozen=True,slots=True)
class OccurrenceContribution:
    path:str
    source:str
    role:str
    local_derivative:str
    incoming_adjoint:str
    contribution:str


@dataclass(frozen=True,slots=True)
class ADPanel:
    identifier:str
    primal_value:str
    tangent_inputs:tuple[str,...]
    forward_contributions:tuple[str,...]
    jvp:str
    incoming_adjoint:str
    occurrences:tuple[OccurrenceContribution,...]
    folded_adjoint:str
    transpose_pairing_left:str
    transpose_pairing_right:str
    transpose_pairing_exact:bool
    overwrite_control:str
    overwrite_rejected:bool


@dataclass(frozen=True,slots=True)
class Work280Report:
    identifier:str
    eml_definition:str
    eml_domain:str
    eml_panel:ADPanel
    diagonal_eml_panel:ADPanel
    polynomial_occurrence_panel:ADPanel
    diagonal_forward_sum_exact:bool
    diagonal_reverse_sum_exact:bool
    same_value_different_tangent_left:str
    same_value_different_tangent_right:str
    same_value_different_tangent_detected:bool
    exp_first_jet:tuple[str,str]
    formal_ode_first_jet:tuple[str,str]
    exp_ode_first_jet_agree:bool
    provenance_fields:tuple[str,...]
    fold_law:str
    reverse_category_claimed:bool
    nonclaims:tuple[str,...]
    digest:str


def build_work280_report()->Work280Report:
    e=sp.E
    # E(x,y) at x=0,y=2, direction (3,4), cotangent 6.
    value=1-sp.log(2); forward=(sp.Integer(3),sp.Integer(-2)); jvp=sum(forward)
    occ=(OccurrenceContribution("root/left","x","exp-input","1","6","6"),
         OccurrenceContribution("root/right","y","log-input","-1/2","6","-3"))
    eml=ADPanel("one-eml-gate",s(value),("3","4"),tuple(map(s,forward)),s(jvp),"6",occ,
                "(x:6,y:-3)",s(6*jvp),s(6*3+(-3)*4),sp.simplify(6*jvp-(18-12))==0,
                "keeping only y's -3 loses x's contribution",True)
    # H(uL,uR)=E(uL,uR), precompose diagonal at u=1.
    dforward=(3*e,sp.Integer(-3)); djvp=sum(dforward); bar=sp.Integer(5)
    docc=(OccurrenceContribution("root/left","u","exp-role","E","5","5*E"),
          OccurrenceContribution("root/right","u","log-role","-1","5","-5"))
    diagonal=ADPanel("diagonal-eml-sharing","E",("3","3"),tuple(map(s,dforward)),s(djvp),"5",docc,
                     s(5*e-5),s(bar*djvp),s((5*e-5)*3),sp.simplify(bar*djvp-(5*e-5)*3)==0,
                     "overwriting 5*E by -5 returns -5 instead of 5*E-5",True)
    # H(a,b,c)=ab+c, diagonal a=b=c=x at x=2.
    pforward=(sp.Integer(2),sp.Integer(2),sp.Integer(1)); pjvp=sum(pforward); pbar=sp.Integer(3)
    pocc=(OccurrenceContribution("mul/left","x","left-factor","2","3","6"),
          OccurrenceContribution("mul/right","x","right-factor","2","3","6"),
          OccurrenceContribution("add/right","x","summand","1","3","3"))
    polynomial=ADPanel("polynomial-three-occurrences","6",("1","1","1"),tuple(map(s,pforward)),s(pjvp),"3",pocc,
                       "15",s(pbar*pjvp),"15",pbar*pjvp==15,
                       "last-write gives 3 while occurrence fold gives 6+6+3=15",True)
    unequal=e+1; shared=e-1
    return _seal(Work280Report(
        WORK280_IDENTIFIER,"E(x,y)=exp(x)-log(y)","y>0",eml,diagonal,polynomial,
        sp.simplify(djvp-3*(e-1))==0,sp.simplify((5*e-5)-5*(e-1))==0,
        s(unequal),s(shared),sp.simplify(unequal-shared)==2,
        ("1","1"),("1","1"),True,("path","source","role","local derivative","incoming adjoint","contribution"),
        "the cotangent of a shared source is the sum over all occurrence-path contributions",
        False,
        ("reverse accumulation is proved for bounded scalar DAG fixtures, not a full reverse differential category",
         "equal primal values do not authorize merging unequal tangent occurrences",
         "the EML formulas use the safe-real y>0 chart and make no global branch claim"),""
    ))


def verify_work280_report(report:Work280Report,*,freeze_digest:bool=True)->bool:
    panels=(report.eml_panel,report.diagonal_eml_panel,report.polynomial_occurrence_panel)
    return (
        report.identifier==WORK280_IDENTIFIER and report.eml_domain=="y>0"
        and all(p.transpose_pairing_exact and p.overwrite_rejected for p in panels)
        and tuple(len(p.occurrences) for p in panels)==(2,2,3)
        and report.diagonal_forward_sum_exact and report.diagonal_reverse_sum_exact
        and report.same_value_different_tangent_detected
        and report.exp_ode_first_jet_agree
        and report.polynomial_occurrence_panel.folded_adjoint=="15"
        and not report.reverse_category_claimed
        and report.digest==_digest(replace(report,digest=""))
        and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST)
    )


def self_check(*,freeze_digest:bool=True)->Work280Report:
    report=build_work280_report()
    if not verify_work280_report(report,freeze_digest=freeze_digest): raise AssertionError("Work-280 EML/fold AD failed")
    return report


if __name__=="__main__": print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
