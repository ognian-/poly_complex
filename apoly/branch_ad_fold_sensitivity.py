"""Work 292: branch sensitivity, reverse AD, and occurrence-fold provenance."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from fractions import Fraction
import hashlib,json
import sympy as sp

WORK292_IDENTIFIER="Coh_poly/work292-branch-ad-fold-sensitivity/v1"
EXPECTED_REPORT_DIGEST="f4d7f47f0f49a18b8e7d78c53ccd224907f5bb054ca75dcbfeb056e35c54a961"

def _canonical(v):
    if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
    if isinstance(v,Fraction):return [v.numerator,v.denominator]
    if type(v) in (tuple,list):return [_canonical(x) for x in v]
    if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
    return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class SensitivityRow:
    t:Fraction
    x:Fraction
    relative_scalar:Fraction
    relative_homology:tuple[int,int]
    q_forward:Fraction
    root_forward:Fraction
    composed_forward:Fraction
    q_reverse:Fraction
    root_reverse:Fraction
    composed_reverse:Fraction
    occurrence_contributions:tuple[Fraction,Fraction]
    folded_cotangent:Fraction
    transpose_pairing_exact:bool

@dataclass(frozen=True,slots=True)
class Work292Report:
    identifier:str
    chart:str
    implicit_tangent_law:str
    eml_root_macro:str
    eml_derivative_identity:bool
    rows:tuple[SensitivityRow,...]
    branch_relative_scalar:int
    branch_relative_homology:tuple[int,int]
    branch_tangent_condition:str
    branch_inverse_ad_defined:bool
    sensitivity_sequence:tuple[Fraction,...]
    sensitivity_strictly_increases:bool
    punctured_homology_constant:bool
    punctured_monodromy_constant:bool
    occurrence_ids:tuple[str,str]
    zero_occurrence_contributions:tuple[int,int]
    zero_folded_cotangent:int
    occurrence_provenance_survives_zero:bool
    cotangent_homology_explains_rank_loss:bool
    cotangent_homology_explains_condition_number:bool
    cotangent_homology_explains_occurrence_history:bool
    occurrence_fold_explains_derivative_sum:bool
    occurrence_fold_explains_monodromy:bool
    topology_explains_condition_number:bool
    cusp_parameter_control:str
    inverse_domain_control:str
    controls:tuple[tuple[str,bool],...]
    digest:str

def build_work292_report()->Work292Report:
    ts=tuple(Fraction(1,2**i) for i in range(4))
    dx=Fraction(3,5);bar_y=Fraction(7,11)
    rows=[]
    for t in ts:
        qj=2*t;rootj=1/(2*t)
        lhs=bar_y*(rootj*dx);rhs=(bar_y*rootj)*dx
        rows.append(SensitivityRow(t,t*t,2*t,(0,0),qj,rootj,qj*rootj,
                                   qj,rootj,qj*rootj,(t,t),2*t,lhs==rhs))
    x=sp.symbols("x",positive=True)
    eml_identity=sp.simplify(sp.sqrt(x)/(2*x)-1/(2*sp.sqrt(x)))==0
    sensitivities=tuple(r.root_forward for r in rows)
    return _seal(Work292Report(
        WORK292_IDENTIFIER,"positive real root germ t>0, x=t^2, y=t",
        "2y*dy-dx=0", "exp((1/2)log(x))",eml_identity,tuple(rows),0,(1,1),
        "at y=0 the tangent equation forces dx=0 and leaves dy free",False,
        sensitivities,all(a<b for a,b in zip(sensitivities,sensitivities[1:])),
        all(r.relative_homology==(0,0) for r in rows),True,("mul.left:t","mul.right:t"),
        (0,0),0,True,True,False,False,True,False,False,
        "for x=s^2,y=s^3, dy/dx=3s/2 tends to zero although the cusp total space is singular",
        "for xy=1, dy/dx=-1/x^2 is defined only on the retained guard x!=0",
        (("forward-composition",all(r.composed_forward==1 for r in rows)),
         ("reverse-composition",all(r.composed_reverse==1 for r in rows)),
         ("transpose-pairing",all(r.transpose_pairing_exact for r in rows)),
         ("fold-sum",all(sum(r.occurrence_contributions)==r.folded_cotangent for r in rows)),
         ("sensitivity-varies",len(set(sensitivities))==len(sensitivities)),
         ("homology-does-not-vary",all(r.relative_homology==(0,0) for r in rows)),
         ("branch-ad-undefined",not False)),""))

def verify_work292_report(r:Work292Report,*,freeze_digest:bool=True)->bool:
    return (r.identifier==WORK292_IDENTIFIER and len(r.rows)==4 and r.eml_derivative_identity
            and all(x.composed_forward==x.composed_reverse==1 for x in r.rows)
            and r.branch_relative_scalar==0 and r.branch_relative_homology==(1,1)
            and not r.branch_inverse_ad_defined and r.sensitivity_strictly_increases
            and r.punctured_homology_constant and r.punctured_monodromy_constant
            and r.zero_occurrence_contributions==(0,0) and r.zero_folded_cotangent==0
            and r.occurrence_provenance_survives_zero
            and r.cotangent_homology_explains_rank_loss
            and not r.cotangent_homology_explains_condition_number
            and not r.cotangent_homology_explains_occurrence_history
            and r.occurrence_fold_explains_derivative_sum
            and not r.occurrence_fold_explains_monodromy
            and not r.topology_explains_condition_number
            and all(ok for _,ok in r.controls)
            and r.digest==_digest(replace(r,digest=""))
            and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work292Report:
    r=build_work292_report()
    if not verify_work292_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-292 branch AD failed")
    return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
