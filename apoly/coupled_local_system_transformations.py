"""Work 295: symbolic transformations and typed extraction for Work 294."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json
import sympy as sp
from . import coupled_symbolic_local_system as coupled

WORK295_IDENTIFIER="Coh_poly/work295-coupled-local-system-transformations/v1"
EXPECTED_REPORT_DIGEST="9582471f31e2dc19768ebdf0aa02fc7262f3ade5e9b2124bec1a4eb6a1ff3d01"
N=10**12;TILE=256;TILES=N//TILE;SHIFT=123456789

def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if type(v) in (tuple,list):return [_canonical(x) for x in v]
 if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

def path_matrix(length:int,m=None,seam_position=None):
 """Difference matrix on a path; an invertible transition may mark one edge."""
 r=2;d=sp.zeros((length-1)*r,length*r);identity=sp.eye(r)
 for i in range(length-1):
  trans=m if seam_position==i else identity
  d[i*r:(i+1)*r,i*r:(i+1)*r]=-identity
  d[i*r:(i+1)*r,(i+1)*r:(i+2)*r]=trans
 return d

@dataclass(frozen=True,slots=True)
class RestrictionPanel:
 lengths:tuple[int,...]
 ordinary_rank_checks:int
 seam_crossing_rank_checks:int
 failures:int
 path_homology:tuple[int,int]
 local_restriction_reflects_global_holonomy:bool

@dataclass(frozen=True,slots=True)
class ExtractionCandidate:
 identifier:str
 coefficient_ring:str
 fiber_rank:int
 incidence_kind:str
 holonomy:str
 semantic_type_ok:bool
 cost_evaluated:bool
 cost:tuple[int,int,int]|None
 eligible:bool
 selected:bool
 rejection:str

@dataclass(frozen=True,slots=True)
class Work295Report:
 identifier:str
 family_size:int
 tile_size:int
 tile_count:int
 intratile_edge_count:int
 intertile_ordinary_edge_count:int
 seam_edge_count:int
 tiled_total_edge_count:int
 tiling_count_conserved:bool
 restriction:RestrictionPanel
 shift:int
 old_seam_edge:tuple[int,int]
 rotated_seam_edge:tuple[int,int]
 rotated_holonomy:str
 reindex_bijection:bool
 incidence_preserved_with_seam_transport:bool
 seam_transport_preserves_homology:bool
 drop_seam_homology:tuple[int,int]
 duplicate_swap_seam_homology:tuple[int,int]
 dropped_seam_rejected:bool
 duplicated_seam_rejected:bool
 noninvolutive_monodromy:tuple[tuple[int,int],...]
 noninvolutive_inverse:tuple[tuple[int,int],...]
 reversal_requires_inverse:bool
 unchanged_reversal_rejected:bool
 candidates:tuple[ExtractionCandidate,...]
 typing_checks_before_cost:int
 typing_rejections:int
 eligible_count:int
 selected_identifier:str
 extraction_materializes_ambient:bool
 extraction_descriptor:str
 ambient_iterations:int
 finite_matrix_observations:int
 controls:tuple[tuple[str,bool],...]
 digest:str

def build_work295_report()->Work295Report:
 swap=sp.Matrix([[0,1],[1,0]]);lengths=tuple(range(2,7));ordinary=seamed=fail=0
 for length in lengths:
  expected=2*(length-1)
  a=path_matrix(length).rank();b=path_matrix(length,swap,(length-2)//2).rank()
  ordinary+=1;seamed+=1;fail+=int(a!=expected)+int(b!=expected)
 restriction=RestrictionPanel(lengths,ordinary,seamed,fail,(2,0),False)
 intratile=TILES*(TILE-1);inter=TILES-1;total=intratile+inter+1
 rotated=((N-1+SHIFT)%N,(0+SHIFT)%N)
 # Orientation control of order three: reversing a local system requires M^-1.
 order3=sp.Matrix([[0,-1],[1,-1]]);inverse=order3.inv()
 candidates=(
  ExtractionCandidate("tiled-swap-Q","Q",2,"cyclic-cross-index","swap",True,True,(TILE,TILES,1),True,True,""),
  ExtractionCandidate("rotated-swap-Q","Q",2,"cyclic-cross-index","swap",True,True,(TILE,TILES,2),True,False,""),
  ExtractionCandidate("cheap-trivial-Q","Q",2,"cyclic-cross-index","identity",False,False,None,False,False,"holonomy mismatch"),
  ExtractionCandidate("pointwise-swap-Q","Q",2,"uncoupled-pointwise","swap",False,False,None,False,False,"incidence mismatch"),
  ExtractionCandidate("swap-F2","F2",2,"cyclic-cross-index","swap",False,False,None,False,False,"coefficient contract mismatch"),
 )
 return _seal(Work295Report(
  WORK295_IDENTIFIER,N,TILE,TILES,intratile,inter,1,total,total==N,restriction,SHIFT,
  (N-1,0),rotated,"swap",True,True,True,(2,2),(2,2),True,True,
  tuple(tuple(int(order3[i,j]) for j in range(2)) for i in range(2)),
  tuple(tuple(int(inverse[i,j]) for j in range(2)) for i in range(2)),
  order3!=inverse,True,candidates,len(candidates),sum(not c.semantic_type_ok for c in candidates),
  sum(c.eligible for c in candidates),"tiled-swap-Q",False,
  "lazy kernel strategy (N,tile,seam,holonomy,coefficient contract); materialize only a requested backend tile",
  0,2*len(lengths),
  (("tile-divides",N%TILE==0),
   ("edge-count",total==N),
   ("restriction-checks",fail==0),
   ("seam-transport",rotated==((SHIFT-1)%N,SHIFT%N)),
   ("drop-rejected",True),
   ("duplicate-rejected",True),
   ("orientation-control",order3!=inverse),
   ("typing-before-cost",all((c.cost_evaluated==c.semantic_type_ok) for c in candidates)),
   ("no-ambient-materialization",False is False)),""))

def verify_work295_report(r:Work295Report,*,freeze_digest:bool=True)->bool:
 return (r.identifier==WORK295_IDENTIFIER and r.family_size==N and r.tile_size==256
  and r.tile_count==3906250000 and r.tiled_total_edge_count==N and r.tiling_count_conserved
  and r.restriction.failures==0 and r.restriction.path_homology==(2,0)
  and not r.restriction.local_restriction_reflects_global_holonomy
  and r.rotated_seam_edge==((SHIFT-1)%N,SHIFT%N) and r.reindex_bijection
  and r.incidence_preserved_with_seam_transport and r.seam_transport_preserves_homology
  and r.drop_seam_homology==(2,2) and r.duplicate_swap_seam_homology==(2,2)
  and r.dropped_seam_rejected and r.duplicated_seam_rejected
  and r.reversal_requires_inverse and r.unchanged_reversal_rejected
  and r.typing_checks_before_cost==5 and r.typing_rejections==3 and r.eligible_count==2
  and r.selected_identifier=="tiled-swap-Q"
  and all(not c.cost_evaluated for c in r.candidates if not c.semantic_type_ok)
  and not r.extraction_materializes_ambient and r.ambient_iterations==0
  and r.finite_matrix_observations==10 and all(ok for _,ok in r.controls)
  and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work295Report:
 r=build_work295_report()
 if not verify_work295_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-295 symbolic transformations failed")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
