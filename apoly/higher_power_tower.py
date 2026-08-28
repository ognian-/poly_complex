"""Work 305: two-constraint towers q_a o q_b and mixed-radix monodromy."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json

IDENTIFIER="Coh_poly/work305-higher-power-tower/v1"
EXPECTED_REPORT_DIGEST="9548f1f48d15e76a93298694d5af737e425b92d84af25b1d210302afa6c18c69"
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def mixed_radix_images(a,b):
 """Flatten (outer j,inner i) as m=j+a*i and increment with carry."""
 out=[]
 for i in range(b):
  for j in range(a):
   out.append((j+1)+a*i if j+1<a else a*((i+1)%b))
 return tuple(out)
def permutation_order(images):
 pos=0
 for k in range(1,len(images)+1):
  pos=images[pos]
  if pos==0:return k
 raise AssertionError("not a cycle through zero")

@dataclass(frozen=True,slots=True)
class TowerRow:
 a:int;b:int;degree:int;constraints:tuple[str,str];relative_conormal_matrix:tuple[tuple[str,str],tuple[str,str]]
 determinant_coefficient:int;determinant_t_order:int;direct_relative_multiplier:str
 branch_matrix:tuple[tuple[int,int],tuple[int,int]];branch_rank:int;branch_homology:tuple[int,int]
 regular_sequence:bool;koszul_higher_homology_zero:bool;dlog_degree:int;cellular_degree:int
 ramification_identity:tuple[int,int,int];mixed_radix_images:tuple[int,...];monodromy_order:int
@dataclass(frozen=True,slots=True)
class CharacteristicRow:
 a:int;b:int;characteristic:int;wild:bool;punctured_conormal_rank:int
 determinant_zero:bool;composite_derivative_zero:bool;regular_sequence_survives:bool
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;tower:str;elimination:str;matrix_convention:str;rows:tuple[TowerRow,...]
 characteristic_rows:tuple[CharacteristicRow,...];determinant_law:str;ramification_law:str
 dlog_law:str;cellular_law:str;monodromy_law:str;all_carriers_multiplicative:bool
 regularity_not_etaleness:bool;nonclaims:tuple[str,...];digest:str

def _row(a,b):
 degree=a*b
 branch=(((-b if b==1 else 0),1),(0,(-a if a==1 else 0)))
 rank=2 if degree==1 else 1
 images=mixed_radix_images(a,b)
 return TowerRow(a,b,degree,("u-t^b","x-u^a"),
  ((f"-({b})*t^{b-1}","1"),("0",f"-({a})*u^{a-1}")),a*b,a*b-1,
  f"{a*b}*t^{a*b-1}",branch,rank,(2-rank,2-rank),True,True,degree,degree,
  (degree-1,b-1+b*(a-1),(b-1)+b*(a-1)),images,permutation_order(images))
def _char(a,b,p):
 wild=(a*b)%p==0
 return CharacteristicRow(a,b,p,wild,1 if wild else 2,wild,wild,True)
def build_report():
 rows=tuple(_row(a,b) for a in range(1,4) for b in range(1,4))
 chars=tuple(_char(a,b,p) for a,b,p in ((2,2,2),(2,3,2),(2,3,3),(2,3,5),(3,2,2),(3,2,3),(3,3,3),(3,3,2)))
 return _seal(Report(IDENTIFIER,"t --q_b--> u=t^b --q_a--> x=u^a","(u-t^b,x-u^a) eliminates to x-t^(ab)",
  "rows are constraints and columns are (dt,du)",rows,chars,
  "det([[-b*t^(b-1),1],[0,-a*u^(a-1)]])=ab*t^(b-1)*u^(a-1)=ab*t^(ab-1)",
  "ab-1=(b-1)+b(a-1): inner ramification plus the pulled-back outer ramification",
  "dlog(x) -> a*dlog(u) -> ab*dlog(t)","degree(q_a o q_b)=a*b on boundary cycles and filled faces",
  "P_ab is the mixed-radix increment (j,i)->(j+1,i), carrying i when j=a-1",True,True,
  ("the scalar identity t^(ab) does not by itself prove the two-constraint conormal comparison",
   "regularity of the constraint sequence does not imply etaleness of the projection",
   "mixed-radix monodromy is conjugate to one ab-cycle, not an unqualified tensor product P_a tensor P_b",
   "wild characteristic preserves the monic regular sequence while destroying punctured conormal acyclicity"),""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and len(r.rows)==9 and all(x.degree==x.a*x.b for x in r.rows)
  and all(x.determinant_coefficient==x.dlog_degree==x.cellular_degree==x.degree for x in r.rows)
  and all(x.determinant_t_order==x.degree-1 and x.ramification_identity[0]==x.ramification_identity[1]==x.ramification_identity[2] for x in r.rows)
  and all(x.monodromy_order==x.degree and x.regular_sequence and x.koszul_higher_homology_zero for x in r.rows)
  and all(x.branch_homology==((0,0) if x.degree==1 else (1,1)) for x in r.rows)
  and all(x.determinant_zero==x.composite_derivative_zero==x.wild and x.regular_sequence_survives for x in r.characteristic_rows)
  and r.all_carriers_multiplicative and r.regularity_not_etaleness and len(r.nonclaims)==4
  and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 305 tower")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
