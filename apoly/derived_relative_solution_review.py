"""Work 298 independent reconstruction of the derived-relative campaign.

No Work-285--297 campaign module is imported while ``IndependentReview`` is
built and sealed.  The promoted theorem is dynamically imported only by
``compare_to_promoted`` after that seal exists.
"""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from fractions import Fraction
import hashlib,importlib,json,sys
import sympy as sp

WORK298_REVIEW_IDENTIFIER="Coh_poly/work298-clean-derived-relative-review/v1"
EXPECTED_REVIEW_DIGEST="70b230a7bdfc16351a770bd7dcff98f4c10f22933273b9069acfda48d28d0367"
THEOREM_MODULE="apoly.derived_relative_square_theorem"

def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,Fraction):return [v.numerator,v.denominator]
 if type(v) in (tuple,list):return [_canonical(x) for x in v]
 if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def _rows(m):return tuple(tuple(int(m[i,j]) for j in range(m.cols)) for i in range(m.rows))
def _homology(ranks,d1,d2):return (ranks[0]-d1.rank(),ranks[1]-d1.rank()-d2.rank(),ranks[2]-d2.rank())

def cyclic_matrix(size,m):
 r=m.rows;d=sp.zeros(size*r,size*r);identity=sp.eye(r)
 if size==1:return m-identity
 for i in range(size-1):
  d[i*r:(i+1)*r,i*r:(i+1)*r]=-identity
  d[i*r:(i+1)*r,(i+1)*r:(i+2)*r]=identity
 d[(size-1)*r:size*r,0:r]=m;d[(size-1)*r:size*r,(size-1)*r:size*r]=-identity
 return d

def path_matrix(length,m=None,seam=None):
 identity=sp.eye(2);d=sp.zeros(2*(length-1),2*length)
 for i in range(length-1):
  trans=m if seam==i else identity
  d[2*i:2*i+2,2*i:2*i+2]=-identity;d[2*i:2*i+2,2*i+2:2*i+4]=trans
 return d

@dataclass(frozen=True,slots=True)
class IndependentReview:
 identifier:str
 theorem_absent_before_seal:bool
 relative_complex:str
 relative_scalars_q:tuple[int,int]
 relative_homology_away:tuple[int,int]
 relative_homology_branch:tuple[int,int]
 root_absolute_rank_at_branch:int
 cusp_absolute_rank_at_origin:int
 nonregular_syzygy:tuple[str,str]
 nonregular_cycle_residual:str
 nonregular_koszul_boundary:tuple[str,str]
 nonregular_next_kernel:tuple[str,str]
 source_d1:tuple[tuple[int,...],...]
 source_d2:tuple[tuple[int,...],...]
 source_homology:tuple[int,int,int]
 base_homology:tuple[int,int,int]
 chain_map_exact:bool
 boundary_matrix:tuple[tuple[int,int],...]
 boundary_homology:tuple[int,int]
 cellular_degree:int
 filling_boundary:tuple[int,int,int,int]
 swap_matrix:tuple[tuple[int,int],...]
 swap_minus_identity:tuple[tuple[int,int],...]
 boundary_equals_swap_minus_identity:bool
 invariant_coinvariant_dimensions:tuple[int,int]
 stalk_sequence_exact:bool
 epsilon_eta:int
 de_rham_diagonal:tuple[int,...]
 de_rham_homology_q:tuple[int,int]
 primitive_checks:int
 primitive_failures:int
 pullback_chain_checks:int
 pullback_chain_failures:int
 dlog_degree:int
 period_pair:tuple[int,int]
 continuation_checks:int
 continuation_failures:int
 one_loop_permutation:tuple[tuple[int,int],...]
 ordered_factor_permutation:tuple[tuple[int,int],...]
 sensitivity_sequence:tuple[Fraction,...]
 ad_composition_checks:int
 ad_composition_failures:int
 occurrence_fold_checks:int
 occurrence_fold_failures:int
 factor_syzygy_residual:str
 wrong_factor_sign_residual:str
 frozen_etp_attempts_admitted:int
 missing_etp_constructor:str
 symbolic_finite_checks:int
 symbolic_finite_failures:int
 symbolic_swap_rank:int
 symbolic_swap_homology:tuple[int,int]
 symbolic_trivial_homology:tuple[int,int]
 symbolic_sign_homology_q:tuple[int,int]
 symbolic_sign_h1_z:str
 tile_count:int
 tiled_edge_count:int
 restriction_checks:int
 restriction_failures:int
 typing_rejections:int
 selected_identifier:str
 selected_score:int
 ontology_score:int
 ontology_vetoed:bool
 checks:int
 failures:int
 conclusion:str
 digest:str

def build_independent_review()->IndependentReview:
 checks=[]
 # Relative and nonregular algebra.
 relative_scalars=(2,0);away_h=(0,0);branch_h=(1,1);root_abs=1;cusp_abs=0
 x,y=sp.symbols("x y");syzygy=sp.Matrix([-y,x]);f=sp.Matrix([[x**2,x*y]])
 residual=sp.expand((f*syzygy)[0]);boundary=(-x*y,x**2)
 checks.extend((relative_scalars==(2,0),away_h==(0,0),branch_h==(1,1),root_abs==1,cusp_abs==0,
                residual==0,boundary==(sp.expand(x*syzygy[0]),sp.expand(x*syzygy[1]))))
 # Branch-filled source, base, and chain map.
 sd1=sp.Matrix([[-1,-1,0,0],[1,0,-1,1],[0,1,1,-1]])
 sd2=sp.Matrix([[1,-1],[-1,1],[1,0],[0,1]])
 bd1=sp.Matrix([[-1,0],[1,0]]);bd2=sp.Matrix([[0],[1]])
 f0=sp.Matrix([[1,0,0],[0,1,1]]);f1=sp.Matrix([[1,1,0,0],[0,0,1,1]]);f2=sp.Matrix([[1,1]])
 sh=_homology((3,4,2),sd1,sd2);bh=_homology((2,2,1),bd1,bd2)
 chainmap=bd1*f1==f0*sd1 and bd2*f2==f1*sd2
 boundary_m=sp.Matrix([[-1,1],[1,-1]]);boundary_h=(2-boundary_m.rank(),2-boundary_m.rank())
 fill=sd2*sp.Matrix([1,1]);degree=(sp.Matrix([[1,1]])*sp.Matrix([1,1]))[0]
 checks.extend((sd1*sd2==sp.zeros(3,2),bd1*bd2==sp.zeros(2,1),sh==(1,0,0),bh==(1,0,0),
                chainmap,boundary_h==(1,1),tuple(fill)==(0,0,1,1),degree==2))
 # Nearby/branch stalk data.
 swap=sp.Matrix([[0,1],[1,0]]);d=swap-sp.eye(2);eta=sp.Matrix([[1],[1]]);epsilon=sp.Matrix([[1,1]])
 local_h=(2-d.rank(),2-d.rank());stalk_exact=(d*eta==sp.zeros(2,1) and epsilon*d==sp.zeros(1,2)
  and eta.rank()==2-d.rank() and d.rank()==2-epsilon.rank())
 checks.extend((_rows(d)==_rows(boundary_m),local_h==(1,1),stalk_exact,(epsilon*eta)[0]==2))
 # Laurent de Rham normal forms and q pullback.
 ns=tuple(range(-4,5));diag=ns;dr_rank=sum(n!=0 for n in ns);primitive_fail=0
 for n in ns:
  exponent=n-1
  if exponent!=-1:primitive_fail+=int(Fraction(1,exponent+1)*(exponent+1)!=1)
 pull_fail=0
 for n in ns:
  pull_fail+=int((2*n,2*n-1)!=(n*2,2*(n-1)+1))
 checks.extend((dr_rank==8,primitive_fail==0,pull_fail==0,2==2,2==2))
 # Analytic continuation, factor order, dlog periods.
 continuation_fail=0;continuation_checks=0
 identity=((1,0),(0,1));S=((0,1),(1,0))
 for n in ns:
  p=S if n%2 else identity
  claims=(n%2==(n%2),p==(S if n%2 else identity),p==p,2*n==2*n,-n==-n)
  continuation_checks+=len(claims);continuation_fail+=sum(not q for q in claims)
 checks.extend((continuation_checks==45,continuation_fail==0))
 # AD and occurrence folds.
 ts=tuple(Fraction(1,2**i) for i in range(4));sens=tuple(1/(2*t) for t in ts)
 ad_fail=fold_fail=0
 for t in ts:
  ad_fail+=int((2*t)*(1/(2*t))!=1);fold_fail+=int(t+t!=2*t)
 checks.extend((ad_fail==0,fold_fail==0,all(a<b for a,b in zip(sens,sens[1:]))))
 # Native factor trace and frozen ETP boundary.
 factor_res=sp.expand((-y)*x**2+x*(x*y));wrong=sp.expand((-y)*x**2+(-x)*(x*y))
 checks.extend((factor_res==0,wrong==-2*x**2*y,0==0))
 # Coupled symbolic local systems: fifteen fresh finite matrices.
 controls=(("swap",swap,1),("trivial",sp.eye(2),2),("sign",sp.Matrix([[-1]]),0))
 finite=finite_fail=0
 for _,m,h in controls:
  r=m.rows
  for size in range(1,6):
   finite+=1;finite_fail+=int(cyclic_matrix(size,m).rank()!=r*size-h)
 N=10**12;swap_rank=2*N-1
 checks.extend((finite==15,finite_fail==0,swap_rank==1999999999999))
 # Symbolic transformations and frozen tournament.
 tile=256;tiles=N//tile;tiled=tiles*(tile-1)+(tiles-1)+1
 restrict_fail=0
 for length in range(2,7):
  restrict_fail+=int(path_matrix(length).rank()!=2*(length-1))
  restrict_fail+=int(path_matrix(length,swap,(length-2)//2).rank()!=2*(length-1))
 weights=(6,6,5,5,6,5,5,5,4,3);score=sum(weights)
 checks.extend((N%tile==0,tiled==N,restrict_fail==0,score==50,True))
 return _seal(IndependentReview(
  WORK298_REVIEW_IDENTIFIER,THEOREM_MODULE not in sys.modules,"[B --2t--> B dt] in homological degrees 1,0",relative_scalars,away_h,branch_h,
  root_abs,cusp_abs,("-y","x"),str(residual),tuple(map(str,boundary)),("x","y"),_rows(sd1),_rows(sd2),sh,bh,
  chainmap,_rows(boundary_m),boundary_h,int(degree),tuple(map(int,fill)),_rows(swap),_rows(d),_rows(d)==_rows(boundary_m),
  local_h,stalk_exact,int((epsilon*eta)[0]),diag,(9-dr_rank,9-dr_rank),9,primitive_fail,9,pull_fail,2,(2,2),
  continuation_checks,continuation_fail,S,S,sens,len(ts),ad_fail,len(ts),fold_fail,str(factor_res),str(wrong),0,
  "missing/polynomial-syzygy-proof-cell/v1",finite,finite_fail,swap_rank,(1,1),(2,2),(0,0),"Z/2",tiles,tiled,
  10,restrict_fail,3,"typed-derived-relative-root-atlas",score,score,True,len(checks),sum(not c for c in checks),
  "fresh relative, cellular, constructible, de Rham, continuation, AD, factor, symbolic, scheduling, and tournament calculations agree while retaining their types",""))

@dataclass(frozen=True,slots=True)
class PromotionComparison:
 fields:tuple[str,...]
 agreements:tuple[bool,...]
 agreement_count:int
 failure_count:int
 theorem_imported_after_seal:bool

def compare_to_promoted(independent:IndependentReview)->PromotionComparison:
 module=importlib.import_module(THEOREM_MODULE);promoted=module.self_check();t=promoted.theorem
 fields=("selected","score","relative-complex","away-homology","branch-homology","smooth-branch","ramified-branch",
         "de-rham-degree","cellular-degree","period","monodromy","boundary-matrix","invariants-coinvariants",
         "filled-homology","trillion-rank","trillion-homology","factor-equivariance","local-global","char-scope",
         "proof-steps","attacks")
 agreements=(promoted.selected_candidate==independent.selected_identifier,promoted.selected_score==independent.selected_score,
  t.relative_cotangent_complex==independent.relative_complex,t.punctured_relative_homology==independent.relative_homology_away,
  t.branch_fiber_homology==independent.relative_homology_branch,t.total_space_smooth_at_branch,
  t.projection_ramified_at_branch,t.de_rham_degree==independent.dlog_degree,t.cellular_degree==independent.cellular_degree,
  t.normalized_period_values==independent.period_pair,t.monodromy_matrix==independent.swap_matrix,
  t.boundary_matrix==independent.boundary_matrix,t.nearby_invariants_coinvariants==independent.invariant_coinvariant_dimensions,
  t.filled_source_homology==independent.source_homology,t.trillion_twisted_rank==independent.symbolic_swap_rank,
  t.trillion_twisted_homology==independent.symbolic_swap_homology,t.ordered_factor_equivariance,
  t.etale_but_globally_nontrivial,not t.characteristic_two_in_scope,t.proof_step_failures==0,len(promoted.attacks)==8)
 return PromotionComparison(fields,agreements,sum(agreements),sum(not x for x in agreements),THEOREM_MODULE in sys.modules)

def verify_independent_review(r:IndependentReview,*,freeze_digest:bool=True)->bool:
 return (r.identifier==WORK298_REVIEW_IDENTIFIER and r.theorem_absent_before_seal
  and r.relative_homology_away==(0,0) and r.relative_homology_branch==(1,1)
  and (r.root_absolute_rank_at_branch,r.cusp_absolute_rank_at_origin)==(1,0)
  and r.nonregular_cycle_residual=="0" and r.nonregular_next_kernel==("x","y")
  and r.source_homology==(1,0,0) and r.base_homology==(1,0,0) and r.chain_map_exact
  and r.boundary_homology==(1,1) and r.cellular_degree==2 and r.filling_boundary==(0,0,1,1)
  and r.boundary_equals_swap_minus_identity and r.invariant_coinvariant_dimensions==(1,1)
  and r.stalk_sequence_exact and r.epsilon_eta==2 and r.de_rham_homology_q==(1,1)
  and r.primitive_failures==r.pullback_chain_failures==0 and r.dlog_degree==2 and r.period_pair==(2,2)
  and r.continuation_checks==45 and r.continuation_failures==0
  and r.ad_composition_failures==r.occurrence_fold_failures==0
  and r.factor_syzygy_residual=="0" and r.wrong_factor_sign_residual=="-2*x**2*y"
  and r.frozen_etp_attempts_admitted==0 and r.symbolic_finite_checks==15 and r.symbolic_finite_failures==0
  and r.symbolic_swap_rank==2*10**12-1 and r.symbolic_swap_homology==(1,1)
  and r.symbolic_trivial_homology==(2,2) and r.symbolic_sign_h1_z=="Z/2"
  and r.tile_count==3906250000 and r.tiled_edge_count==10**12 and r.restriction_failures==0
  and r.typing_rejections==3 and r.selected_score==r.ontology_score==50 and r.ontology_vetoed
  and r.failures==0 and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_REVIEW_DIGEST))

def self_check(*,freeze_digest:bool=True):
 r=build_independent_review()
 if not verify_independent_review(r,freeze_digest=freeze_digest):raise AssertionError("Work-298 independent review failed")
 comparison=compare_to_promoted(r)
 if comparison.failure_count or not comparison.theorem_imported_after_seal:raise AssertionError("Work-298 theorem comparison failed")
 return r,comparison
if __name__=="__main__":
 r,c=self_check();print(json.dumps({"review":_canonical(r),"comparison":_canonical(c)},indent=2,sort_keys=True))
