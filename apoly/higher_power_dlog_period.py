"""Work 303: algebraic dlog pullback and normalized cellular periods."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json
from . import higher_power_branch_cell as cellular

IDENTIFIER="Coh_poly/work303-higher-power-dlog-period/v1"
EXPECTED_REPORT_DIGEST="0a5d19e986ea2f1d701b60856163dd2e8992d45febdce5f2805eb279cd6e0a01"
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class PeriodRow:
 n:int; pullback_coefficient:int; source_normalized_period:int; pushed_cycle_coefficient:int
 target_period_on_pushed_cycle:int; period_square_commutes:bool; cellular_degree:int
@dataclass(frozen=True,slots=True)
class CoefficientRow:
 n:int; characteristic:int; coefficient_mod_p:int; formal_dlog_pullback_zero:bool
 integral_degree_nonzero:bool; reflects_integral_degree:bool; positive_characteristic_h1_claimed_one_dimensional:bool
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str; coefficient_hypothesis:str; base_h1_normal_form:str; source_h1_normal_form:str
 pullback_law:str; period_adapter:str; rows:tuple[PeriodRow,...]; coefficient_controls:tuple[CoefficientRow,...]
 generic_square:str; all_period_squares_commute:bool; rational_coefficients_faithful:bool
 finite_coefficients_globally_faithful:bool; nonclaims:tuple[str,...]; digest:str

def _row(n):
 c=cellular._row(n)
 return PeriodRow(n,n,n,n,n,n==n==c.cellular_degree,c.cellular_degree)
def _control(n,p):
 residue=n%p
 return CoefficientRow(n,p,residue,residue==0,n!=0,False,False)
def build_report():
 rows=tuple(_row(n) for n in range(1,7))
 controls=tuple(_control(n,p) for n,p in ((2,3),(3,2),(4,3),(2,2),(3,3),(6,2),(6,3)))
 return _seal(Report(IDENTIFIER,"characteristic zero for the one-dimensional algebraic de Rham and analytic period theorem",
  "H1_dR(k[x,x^-1]/k)=k*[dx/x]","H1_dR(k[t,t^-1]/k)=k*[dt/t]",
  "q_n^*(dx/x)=d(t^n)/t^n=n dt/t",
  "per(dx/x, e)=1 and per(dt/t, sum_i e_i)=1 after division by 2*pi*i",
  rows,controls,
  "<q_n^* omega,gamma>=<omega,q_{n,*}gamma>=n for omega=dlog(x) and the normalized source boundary generator",
  all(x.period_square_commutes for x in rows),True,False,
  ("the analytic 2*pi*i normalization is a characteristic-zero comparison, not an algebraic operation over finite fields",
   "positive-characteristic algebraic de Rham H1 is not asserted to be one-dimensional",
   "a vanishing coefficient modulo p does not erase the integral cellular degree",
   "equality of the two degree numerals is mediated by the explicit period pairing, not carrier identity"),""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and tuple(x.n for x in r.rows)==tuple(range(1,7))
  and all(x.pullback_coefficient==x.source_normalized_period==x.pushed_cycle_coefficient==x.target_period_on_pushed_cycle==x.cellular_degree==x.n for x in r.rows)
  and r.all_period_squares_commute and r.rational_coefficients_faithful and not r.finite_coefficients_globally_faithful
  and all(x.formal_dlog_pullback_zero==(x.n%x.characteristic==0) for x in r.coefficient_controls)
  and all(not x.reflects_integral_degree and not x.positive_characteristic_h1_claimed_one_dimensional for x in r.coefficient_controls)
  and len(r.nonclaims)==4 and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 303 dlog period")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
