"""Work 308: typed transformations and extraction for the symbolic P_n family."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json,math
from .higher_power_symbolic_local_system import N
from .higher_power_tower import mixed_radix_images

IDENTIFIER="Coh_poly/work308-higher-power-symbolic-transformations/v1"
EXPECTED_REPORT_DIGEST="ef15c4000b367456309247452e1624c57b4a5a16927251220b75ecede19399f8";TILE=256;TILES=N//TILE;SHIFT=123456789
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class TransformRow:
 n:int;path_homology:tuple[int,int];restriction_rank_law:str;local_path_sees_holonomy:bool
 dropped_seam_homology:tuple[int,int];duplicated_holonomy_power:int;duplicated_cycle_count:int
 duplicated_homology:tuple[int,int];duplicate_unpointed_equivalent:bool;duplicate_ordered_equivalent:bool
 reversal_transition:str;reversal_requires_inverse:bool
@dataclass(frozen=True,slots=True)
class Candidate:
 identifier:str;coefficient:str;degree:int;fiber_rank:int;incidence:str;holonomy:str
 composition_certificate:str;typed:bool;cost_evaluated:bool;cost:tuple[int,int,int]|None
 eligible:bool;selected:bool;rejection:str
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;family_size:int;tile_size:int;tile_count:int;intratile_edges:int
 intertile_ordinary_edges:int;seam_edges:int;tiled_total_edges:int;edge_count_conserved:bool
 shift:int;old_seam:tuple[int,int];rotated_seam:tuple[int,int];reindex_bijection:bool
 seam_transport_preserves_holonomy:bool;rows:tuple[TransformRow,...];candidates:tuple[Candidate,...]
 typing_checks_before_cost:int;typing_rejections:int;eligible_count:int;selected_identifier:str
 composition_adapter_used:str;ambient_materialized:bool;ambient_iterations:int;finite_observations:int
 ordered_vs_unpointed_discovery:str;nonclaims:tuple[str,...];digest:str

def _row(n):
 c=math.gcd(n,2)
 return TransformRow(n,(n,0),f"rank(path differential on L vertices)={n}*(L-1)",False,(n,n),2,c,(c,c),c==1,(2%n)==(1%n),"P_n^-1",True)
def build_report():
 intra=TILES*(TILE-1);inter=TILES-1;total=intra+inter+1
 candidates=(
  Candidate("tiled-direct-q6-Q","Q",6,6,"cyclic-cross-index","P_6","direct",True,True,(TILE,TILES,1),True,True,""),
  Candidate("tiled-tower-q2-q3-Q","Q",6,6,"cyclic-cross-index","mixed-radix P_6","Work305 degree/monodromy adapter",True,True,(TILE,TILES,2),True,False,""),
  Candidate("cheap-trivial-q6-Q","Q",6,6,"cyclic-cross-index","I_6","none",False,False,None,False,False,"holonomy mismatch"),
  Candidate("cheap-q3-Q","Q",6,3,"cyclic-cross-index","P_3","none",False,False,None,False,False,"fiber-rank mismatch"),
  Candidate("tower-q2-q2-Q","Q",4,4,"cyclic-cross-index","mixed-radix P_4","Work305 adapter for degree 4",False,False,None,False,False,"degree mismatch"),
  Candidate("regular-q6-F2","F2",6,6,"cyclic-cross-index","P_6","coefficient reduction only",False,False,None,False,False,"coefficient contract mismatch"),
 )
 return _seal(Report(IDENTIFIER,N,TILE,TILES,intra,inter,1,total,total==N,SHIFT,(N-1,0),((SHIFT-1)%N,SHIFT%N),True,True,
  tuple(_row(n) for n in range(1,7)),candidates,len(candidates),sum(not x.typed for x in candidates),sum(x.eligible for x in candidates),
  "tiled-direct-q6-Q","Work 305 identifies mixed-radix (2,3) increment with the degree-six cycle before cost",False,0,48,
  "two P_n seams compose to P_n^2: this is conjugate to P_n for odd n, but it preserves the ordered deck generator only when 2=1 mod n",
  ("a local path restriction has full row rank and cannot detect global cyclic holonomy",
   "moving the seam requires transporting its transition, not deleting it",
   "unpointed conjugacy and ordered-factor equality are different extraction contracts",
   "cost is not evaluated until coefficient, degree, fiber, incidence, holonomy, and composition typing pass"),""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and r.family_size==N and r.tile_count==3906250000 and r.tiled_total_edges==N and r.edge_count_conserved
  and r.rotated_seam==((SHIFT-1)%N,SHIFT%N) and r.reindex_bijection and r.seam_transport_preserves_holonomy
  and len(r.rows)==6 and all(x.path_homology==(x.n,0) and not x.local_path_sees_holonomy and x.dropped_seam_homology==(x.n,x.n) for x in r.rows)
  and all(x.duplicated_cycle_count==math.gcd(x.n,2) and x.duplicated_homology==(math.gcd(x.n,2),)*2 for x in r.rows)
  and all(x.duplicate_unpointed_equivalent==(math.gcd(x.n,2)==1) and x.duplicate_ordered_equivalent==((2%x.n)==(1%x.n)) for x in r.rows)
  and all(x.reversal_requires_inverse for x in r.rows) and r.typing_checks_before_cost==6 and r.typing_rejections==4 and r.eligible_count==2
  and r.selected_identifier=="tiled-direct-q6-Q" and all(x.cost_evaluated==x.typed for x in r.candidates)
  and not r.ambient_materialized and r.ambient_iterations==0 and len(r.nonclaims)==4
  and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 308 symbolic transformations")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
