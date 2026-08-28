"""Work 306: AD, occurrence folds, conditioning, and branch jets of t^n."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json,math

IDENTIFIER="Coh_poly/work306-higher-power-ad-jets/v1"
EXPECTED_REPORT_DIGEST="fc718b1b3a604b0e6c8536e9ef350a1fa5678c000d8d076a7c8b10f232a9bf00"
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":"),allow_nan=False).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class ADRow:
 n:int;forward_rule:str;reverse_rule:str;occurrence_count:int;each_occurrence_contribution:str
 fold_sum_rule:str;fold_coefficient:int;relative_condition_number:int
 inverse_derivative:str;inverse_pole_order:int;first_nonconstant_ordinary_jet_order_char0:int
 ordinary_value_at_detection:int;hasse_detection_order:int;hasse_value_at_detection:int
@dataclass(frozen=True,slots=True)
class CharacteristicJetRow:
 n:int;characteristic:int;first_derivative_identically_zero:bool
 ordinary_branch_detection_order:int|None;ordinary_degree_signal_survives:bool
 hasse_branch_detection_order:int;hasse_degree_signal_survives:bool
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;diagonal_factorization:str;forward_reverse_duality:str;rows:tuple[ADRow,...]
 characteristic_rows:tuple[CharacteristicJetRow,...];fiber_only_distinguishes_degree:bool
 ramification_order_from_derivative:str;function_jet_detection:str;ordinary_modular_failure_boundary:str
 hasse_reopening:str;condition_statement:str;all_occurrence_folds_match:bool
 nonclaims:tuple[str,...];digest:str

def _ad(n):
 return ADRow(n,f"(t,dt)->(t^{n},{n}*t^{n-1}dt)",f"bar_t += bar_x*{n}*t^{n-1}",n,
  f"t^{n-1}",f"sum_(i=1)^{n} t^{n-1}={n}*t^{n-1}",n,n,
  f"1/({n}*t^{n-1})",n-1,n,math.factorial(n),n,1)
def _char(n,p):
 survives=p>n
 return CharacteristicJetRow(n,p,n%p==0,n if survives else None,survives,n,True)
def build_report():
 rows=tuple(_ad(n) for n in range(1,7));chars=tuple(_char(n,p) for n in range(1,7) for p in (2,3,5,7))
 return _seal(Report(IDENTIFIER,
  "t -> (t,...,t) by n-fold copy, then mu_n(x_1,...,x_n)=product_i x_i",
  "the diagonal tangent is copied forward; the n cotangent occurrence contributions are summed backward",rows,chars,False,
  "ord_0(D(t^n))=n-1 in characteristic zero (and whenever n is nonzero in the field)",
  "the first nonconstant ordinary Taylor derivative at zero is order n with value n! in characteristic zero",
  "in characteristic p, ordinary derivatives at zero detect n exactly iff n<p; loss begins at p<=n, earlier than the global first-derivative failure p|n",
  "Hasse D^[r](t^n)=binomial(n,r)t^(n-r), so the first nonzero branch coefficient is always r=n with value 1",
  "on t!=0 the relative condition number of t^n is n, while the inverse absolute derivative has pole order n-1 at the branch",
  all(x.fold_coefficient==x.n==x.relative_condition_number for x in rows),
  ("branch-fiber cotangent dimensions (1,1) do not distinguish n>1",
   "AD conditioning and cotangent homology are related through the derivative but are not the same invariant",
   "ordinary derivative jets are not characteristic-free degree detectors",
   "the Hasse-jet repair is retained as a typed reopening, not used to rewrite the cotangent carrier"),""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and len(r.rows)==6 and len(r.characteristic_rows)==24
  and all(x.occurrence_count==x.fold_coefficient==x.relative_condition_number==x.n for x in r.rows)
  and all(x.inverse_pole_order==x.n-1 and x.first_nonconstant_ordinary_jet_order_char0==x.n and x.ordinary_value_at_detection==math.factorial(x.n) for x in r.rows)
  and all(x.hasse_detection_order==x.n and x.hasse_value_at_detection==1 for x in r.rows)
  and all(x.first_derivative_identically_zero==(x.n%x.characteristic==0) for x in r.characteristic_rows)
  and all(x.ordinary_degree_signal_survives==(x.characteristic>x.n) and x.ordinary_branch_detection_order==(x.n if x.characteristic>x.n else None) for x in r.characteristic_rows)
  and all(x.hasse_degree_signal_survives and x.hasse_branch_detection_order==x.n for x in r.characteristic_rows)
  and not r.fiber_only_distinguishes_degree and r.all_occurrence_folds_match and len(r.nonclaims)==4
  and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 306 AD/jets")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
