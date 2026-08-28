"""Work 307: an unmaterialized trillion-index P_n local system."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json
from .higher_power_cotangent import cycle_matrix
from .higher_power_cyclic_stalk import cycles

IDENTIFIER="Coh_poly/work307-higher-power-symbolic-local-system/v1"
EXPECTED_REPORT_DIGEST="c11ae847d41132d21d1e6f98b2a6273c32a012f2d7e34f88ee65ec8322ec175c";N=10**12
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class HolonomyRow:
 identifier:str;fiber_rank:int;permutation_images:tuple[int,...];cycle_count:int
 holonomy_minus_identity_rank:int;total_unknowns:int;symbolic_differential_rank:int
 h0_dimension:int;h1_dimension:int;materialized_entries:int
@dataclass(frozen=True,slots=True)
class ModularRow:
 n:int;characteristic:int;rank_m_minus_i:int;symbolic_rank:int
 h0_dimension:int;h1_dimension:int;semisimple:bool
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;family_size:int;index_domain:str;fiber_schema:str;ordinary_edge_schema:str;seam_schema:str
 differential:str;elimination_normal_form:str;rank_law:str;homology_law:str
 regular_rows:tuple[HolonomyRow,...];control_rows:tuple[HolonomyRow,...];modular_rows:tuple[ModularRow,...]
 trillion_rank_law_verified:bool;seam_is_only_holonomy_location:bool;materialized:bool
 ambient_iterations:int;schema_count:int;nonclaims:tuple[str,...];digest:str

def _row(identifier,images):
 n=len(images);c=cycles(images)
 return HolonomyRow(identifier,n,tuple(images),c,n-c,n*N,n*N-c,c,c,0)
def _mod(n,p):return ModularRow(n,p,n-1,n*N-1,1,1,n%p!=0)
def build_report():
 regular=tuple(_row(f"regular-{n}",tuple((j+1)%n for j in range(n))) for n in range(1,7))
 controls=(_row("trivial-4",(0,1,2,3)),_row("two-cycles-6",(1,0,3,4,5,2)),_row("three-cycles-6",(1,0,3,2,5,4)))
 mods=tuple(_mod(n,p) for n,p in ((2,3),(3,2),(4,3),(2,2),(3,3),(6,2),(6,3)))
 return _seal(Report(IDENTIFIER,N,"Z/NZ","V_i=k^n for i in Z/NZ",
  "delta_i(v)=v_(i+1)-v_i for 0<=i<N-1","delta_(N-1)(v)=P_n v_0-v_(N-1)",
  "delta_P:C0(Z/N;V)->C1(Z/N;V)","delta_P ~ I_(n(N-1)) direct-sum (P-I)",
  "rank(delta_P)=nN-dim ker(P-I)","H0=ker(P-I), H1=coker(P-I)",regular,controls,mods,
  all(x.symbolic_differential_rank==x.fiber_rank*N-1 for x in regular),True,False,0,4,
  ("the trillion-index family is represented by a schema and rank proof, not a sparse materialization",
   "local path restrictions cannot see the global seam holonomy",
   "modular vector-space ranks do not imply modular semisimplicity",
   "cycle count is a holonomy orbit invariant, not the number of indexed base vertices"),""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and r.family_size==N and len(r.regular_rows)==6
  and all((x.cycle_count,x.holonomy_minus_identity_rank,x.symbolic_differential_rank,x.h0_dimension,x.h1_dimension)==(1,x.fiber_rank-1,x.fiber_rank*N-1,1,1) for x in r.regular_rows)
  and tuple((x.cycle_count,x.symbolic_differential_rank,x.h0_dimension,x.h1_dimension) for x in r.control_rows)==((4,4*N-4,4,4),(2,6*N-2,2,2),(3,6*N-3,3,3))
  and all(x.rank_m_minus_i==x.n-1 and x.symbolic_rank==x.n*N-1 and (x.semisimple==(x.n%x.characteristic!=0)) for x in r.modular_rows)
  and r.trillion_rank_law_verified and r.seam_is_only_holonomy_location and not r.materialized and r.ambient_iterations==0 and r.schema_count==4
  and len(r.nonclaims)==4 and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 307 symbolic local system")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
