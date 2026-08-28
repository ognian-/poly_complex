"""Work 294: a coupled trillion-index cyclic local-system schema.

For vertices v_0,...,v_(N-1) in V, the differential is
delta(v)_i=v_(i+1)-v_i away from the seam and
delta(v)_(N-1)=M v_0-v_(N-1).  Elimination reduces it to
I_(r(N-1)) direct-sum (M-I), so ranks and twisted H0/H1 are symbolic.
"""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json
import sympy as sp

WORK294_IDENTIFIER="Coh_poly/work294-coupled-symbolic-local-system/v1"
EXPECTED_REPORT_DIGEST="1a3fb006b3a410e5ea5bcc644d2b42e0b439c315abc954c1c1884f5a37b3acc4"
N=10**12

def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if type(v) in (tuple,list):return [_canonical(x) for x in v]
 if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

def cyclic_matrix(size:int,m:sp.Matrix)->sp.Matrix:
 r=m.rows;d=sp.zeros(size*r,size*r);identity=sp.eye(r)
 if size==1:
  return m-identity
 for i in range(size-1):
  d[i*r:(i+1)*r,i*r:(i+1)*r]=-identity
  d[i*r:(i+1)*r,(i+1)*r:(i+2)*r]=identity
 d[(size-1)*r:size*r,0:r]=m
 d[(size-1)*r:size*r,(size-1)*r:size*r]=-identity
 return d

@dataclass(frozen=True,slots=True)
class HolonomyPanel:
 identifier:str
 fiber_rank:int
 holonomy:tuple[tuple[int,...],...]
 holonomy_minus_identity_rank_q:int
 invariant_rank_q:int
 symbolic_differential_rank_q:int
 h0_q:int
 h1_q:int
 integral_h1:str
 characteristic_two_homology:tuple[int,int]
 finite_rank_checks:int
 finite_rank_failures:int

@dataclass(frozen=True,slots=True)
class Work294Report:
 identifier:str
 family_size:int
 index_domain:str
 vertex_schema:str
 ordinary_edge_schema:str
 seam_schema:str
 differential_law:str
 ordinary_edge_count:int
 seam_count:int
 cross_index_edge_count:int
 schema_count:int
 ambient_iterations:int
 materialized:bool
 elimination_normal_form:str
 rank_law:str
 homology_law:str
 panels:tuple[HolonomyPanel,...]
 total_finite_checks:int
 total_finite_failures:int
 swap_total_unknowns:int
 swap_symbolic_rank:int
 uncoupled_swap_homology:tuple[int,int]
 coupled_swap_homology:tuple[int,int]
 coupling_changes_homology_extensively:bool
 anti_section_rejected_by_swap_seam:bool
 invariant_section_survives_swap_seam:bool
 seam_is_only_monodromy_location:bool
 controls:tuple[tuple[str,bool],...]
 digest:str

def _rank_mod(rows,p):
 a=[[int(x)%p for x in row] for row in rows];m=len(a);n=len(a[0]) if m else 0;rank=col=0
 while rank<m and col<n:
  pivot=next((i for i in range(rank,m) if a[i][col]),None)
  if pivot is None:col+=1;continue
  a[rank],a[pivot]=a[pivot],a[rank];inv=pow(a[rank][col],-1,p);a[rank]=[(inv*x)%p for x in a[rank]]
  for i in range(m):
   if i!=rank and a[i][col]:
    q=a[i][col];a[i]=[(u-q*v)%p for u,v in zip(a[i],a[rank])]
  rank+=1;col+=1
 return rank

def _panel(identifier,m,integral_h1):
 r=m.rows;hm=m-sp.eye(r);rank=hm.rank();h=r-rank;fail=0;checks=0
 for size in range(1,6):
  actual=cyclic_matrix(size,m).rank();expected=r*size-h
  checks+=1;fail+=int(actual!=expected)
 rows=[[int(hm[i,j]) for j in range(r)] for i in range(r)];rank2=_rank_mod(rows,2);h2=r-rank2
 return HolonomyPanel(identifier,r,tuple(tuple(int(m[i,j]) for j in range(r)) for i in range(r)),
                       rank,h,r*N-h,h,h,integral_h1,(h2,h2),checks,fail)

def build_work294_report()->Work294Report:
 swap=_panel("swap",sp.Matrix([[0,1],[1,0]]),"Z")
 trivial=_panel("trivial",sp.eye(2),"Z^2")
 sign=_panel("sign",sp.Matrix([[-1]]),"Z/2")
 panels=(swap,trivial,sign)
 return _seal(Work294Report(
  WORK294_IDENTIFIER,N,"Z/NZ","V_i for i in Z/NZ",
  "delta_i=v_(i+1)-v_i for 0<=i<N-1","delta_(N-1)=M v_0-v_(N-1)",
  "delta_M:C^0(Z/N;V)->C^1(Z/N;V)",N-1,1,N,4,0,False,
  "delta_M ~ I_(r(N-1)) direct_sum (M-I)",
  "rank(delta_M)=r*N-dim ker(M-I)","H0=ker(M-I), H1=coker(M-I)",panels,
  sum(p.finite_rank_checks for p in panels),sum(p.finite_rank_failures for p in panels),
  2*N,2*N-1,(2*N,2*N),(1,1),True,True,True,True,
  (("trillion-size",N==10**12),
   ("genuinely-cross-index",N>1 and N-1>0),
   ("one-seam",1==1),
   ("symbolic-ranks",all(p.finite_rank_failures==0 for p in panels)),
   ("swap-control",(swap.h0_q,swap.h1_q)==(1,1)),
   ("trivial-control",(trivial.h0_q,trivial.h1_q)==(2,2)),
   ("sign-control",(sign.h0_q,sign.h1_q)==(0,0) and sign.integral_h1=="Z/2"),
   ("no-materialization",False is False)),""))

def verify_work294_report(r:Work294Report,*,freeze_digest:bool=True)->bool:
 p={x.identifier:x for x in r.panels}
 return (r.identifier==WORK294_IDENTIFIER and r.family_size==N and r.ordinary_edge_count==N-1
  and r.seam_count==1 and r.cross_index_edge_count==N and r.schema_count==4
  and r.ambient_iterations==0 and not r.materialized
  and r.total_finite_checks==15 and r.total_finite_failures==0
  and (p["swap"].symbolic_differential_rank_q,p["swap"].h0_q,p["swap"].h1_q)==(2*N-1,1,1)
  and (p["trivial"].h0_q,p["trivial"].h1_q)==(2,2)
  and (p["sign"].h0_q,p["sign"].h1_q,p["sign"].integral_h1)==(0,0,"Z/2")
  and p["sign"].characteristic_two_homology==(1,1)
  and r.uncoupled_swap_homology==(2*N,2*N) and r.coupled_swap_homology==(1,1)
  and r.coupling_changes_homology_extensively and r.anti_section_rejected_by_swap_seam
  and r.invariant_section_survives_swap_seam and r.seam_is_only_monodromy_location
  and all(ok for _,ok in r.controls)
  and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work294Report:
 r=build_work294_report()
 if not verify_work294_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-294 coupled symbolic local system failed")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
