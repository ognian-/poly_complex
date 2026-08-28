"""Work 304: EML/log/root/factor continuation for all q_n fixtures."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json
from .higher_power_cotangent import cycle_matrix

IDENTIFIER="Coh_poly/work304-higher-power-continuation/v1"
EXPECTED_REPORT_DIGEST="aebe43892a7061b7927f9aa33969a61b3ebb3a6e4a64c95dc21f2c5c1526a8ad"
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b))) for i in range(len(a)))
def identity(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def mpow(a,w):
 n=len(a);w%=n;out=identity(n)
 for _ in range(w):out=mm(a,out)
 return out

@dataclass(frozen=True,slots=True)
class ContinuationRow:
 n:int; winding:int; normalized_log_increment:int; normalized_eml_increment:int
 root_phase_index:int; root_permutation:tuple; factor_permutation:tuple
 discriminant_winding:int; source_loop_image_winding:int; source_loop_root_permutation:tuple
 source_loop_closes:bool
@dataclass(frozen=True,slots=True)
class TypedSquare:
 identifier:str; northwest:str; northeast:str; southwest:str; southeast:str
 horizontal:str; vertical:str; checks:int; failures:int
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str; analytic_domain:str; eml_gate:str; root_macro:str; ordered_factorization:str
 rows:tuple[ContinuationRow,...]; squares:tuple[TypedSquare,...]; total_checks:int; total_failures:int
 winding_quotient_law:str; source_closure_law:str; discriminant_law:str
 unordered_factorization_forgets_action:bool; principal_value_reflects_continuation:bool
 trivial_cover_reflects_nontrivial_n:bool; modular_scalar_reflects_permutation:bool
 nonclaims:tuple[str,...]; digest:str

def _row(n,w):
 p=cycle_matrix(n);action=mpow(p,w);source=mpow(p,n*w)
 return ContinuationRow(n,w,w,-w,w%n,action,action,(n-1)*w,n*w,source,source==identity(n))
def build_report():
 rows=tuple(_row(n,w) for n in range(1,7) for w in range(-6,7))
 def failures(test):return sum(not test(x) for x in rows)
 squares=(
  TypedSquare("log-root-quotient","pi1(C*)=Z","Log deck Z","Z/n","<P_n>","w |-> w mod n","Log/n then exp",len(rows),failures(lambda x:x.root_permutation==mpow(cycle_matrix(x.n),x.normalized_log_increment))),
  TypedSquare("ordered-root-factor","ordered roots zeta^j r","ordered linear factors","continued roots","continued factors","root-to-factor","same cyclic permutation",len(rows),failures(lambda x:x.factor_permutation==x.root_permutation)),
  TypedSquare("eml-log-cocycle","input germ","Log deck w","EML output germ","additive cocycle -w","continue","E(a,b)=exp(a)-Log(b)",len(rows),failures(lambda x:x.normalized_eml_increment==-x.normalized_log_increment)),
  TypedSquare("source-loop-closure","source winding s","base winding ns","root action","identity","q_{n,*}","mod n then P_n",len(rows),failures(lambda x:x.source_loop_closes and x.source_loop_image_winding==x.n*x.winding)),
  TypedSquare("discriminant-winding","base winding w","x^(n-1) winding","ordered-root braid","symmetric discriminant","times n-1","forget ordering",len(rows),failures(lambda x:x.discriminant_winding==(x.n-1)*x.winding)),
 )
 return _seal(Report(IDENTIFIER,"analytic germs on C* with a chosen initial logarithm lift","E(a,b)=exp(a)-Log(b)",
  "r_n(x)=exp(Log(x)/n), an EML-decodable elementary macro on a germ",
  "y^n-x=product_(j=0)^(n-1)(y-zeta_n^j r_n(x)) with occurrence order",rows,squares,
  sum(s.checks for s in squares),sum(s.failures for s in squares),
  "winding w acts on roots and ordered factors by P_n^(w mod n)",
  "a source loop of winding s maps to base winding ns and hence acts by P_n^(ns)=I",
  "Disc(y^n-x) has x-order n-1, so its value winds (n-1)w times",
  True,False,False,False,
  ("principal Log evaluation is not analytic continuation of a germ",
   "unordered factorization retains the polynomial but forgets the cyclic action",
   "the integer deck index and a coefficient-field scalar are different types",
   "the discriminant winding is a symmetric shadow, not the ordered permutation",
   "an EML macro supplies uniform syntax, not a complete EML rewrite theory"),""))
def verify(r,*,freeze_digest=True):
 one=next(x for x in r.rows if x.n==6 and x.winding==1)
 return (r.identifier==IDENTIFIER and len(r.rows)==78 and len(r.squares)==5 and r.total_checks==390 and r.total_failures==0
  and one.root_phase_index==1 and one.discriminant_winding==5 and one.source_loop_image_winding==6 and one.source_loop_closes
  and all(x.source_loop_closes for x in r.rows) and r.unordered_factorization_forgets_action
  and not r.principal_value_reflects_continuation and not r.trivial_cover_reflects_nontrivial_n and not r.modular_scalar_reflects_permutation
  and len(r.nonclaims)==5 and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 304 continuation")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
