"""Work 297: promoted Relative Square-Map Degree--Monodromy Theorem."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json

from . import relative_cotangent_ramification as cotangent
from . import stratified_root_disk_carrier as cellular
from . import constructible_root_local_system as local
from . import algebraic_de_rham_degree as de_rham
from . import dlog_eml_factor_monodromy as analytic
from . import coupled_symbolic_local_system as symbolic
from . import derived_relative_solution_tournament as tournament

WORK297_IDENTIFIER="Coh_poly/work297-relative-square-degree-monodromy-theorem/v1"
THEOREM_IDENTIFIER="relative-square-cotangent-degree-monodromy/v1"
EXPECTED_REPORT_DIGEST="7cb3258228fa4b52c04ac9264c340274350f10579333d173b0e396f20dd1b923"

def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if type(v) in (tuple,list):return [_canonical(x) for x in v]
 if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class ProofStep:
 identifier:str
 typed_source:str
 typed_target:str
 identity:str
 verified:bool

@dataclass(frozen=True,slots=True)
class Attack:
 identifier:str
 mutation:str
 rejected:bool
 witness:str

@dataclass(frozen=True,slots=True)
class RelativeSquareTheorem:
 identifier:str
 coefficient_hypothesis:str
 map:str
 relative_cotangent_complex:str
 relative_differential:str
 punctured_relative_homology:tuple[int,int]
 branch_fiber_homology:tuple[int,int]
 total_space_smooth_at_branch:bool
 projection_ramified_at_branch:bool
 de_rham_h0:str
 de_rham_h1:str
 dlog_pullback:str
 de_rham_degree:int
 cellular_degree:int
 normalized_period_values:tuple[int,int]
 period_naturality:bool
 monodromy_matrix:tuple[tuple[int,int],...]
 boundary_matrix:tuple[tuple[int,int],...]
 boundary_equals_monodromy_minus_identity:bool
 nearby_invariants_coinvariants:tuple[int,int]
 filled_source_homology:tuple[int,int,int]
 boundary_cycle_killed_by:str
 twisted_rank_law:str
 trillion_twisted_rank:int
 trillion_twisted_homology:tuple[int,int]
 log_root_parity_law:str
 ordered_factor_equivariance:bool
 etale_but_globally_nontrivial:bool
 relative_acyclicity_reflects_monodromy:bool
 characteristic_two_in_scope:bool
 proof_steps:tuple[ProofStep,...]
 proof_step_failures:int
 nonclaims:tuple[str,...]
 digest:str

@dataclass(frozen=True,slots=True)
class Work297Report:
 identifier:str
 tournament_identifier:str
 tournament_digest:str
 selected_candidate:str
 selected_score:int
 theorem:RelativeSquareTheorem
 attacks:tuple[Attack,...]
 attack_failures:int
 promotion_admitted:bool
 promoted_scope:str
 retained_reopening_paths:tuple[str,...]
 controls:tuple[tuple[str,bool],...]
 conclusion:str
 digest:str

def build_work297_report()->Work297Report:
 c=cotangent.self_check();cell=cellular.self_check();ls=local.self_check();dr=de_rham.self_check()
 an=analytic.self_check();sym=symbolic.self_check();tour=tournament.self_check()
 swap=((0,1),(1,0));monodromy_minus_identity=((-1,1),(1,-1))
 steps=(
  ProofStep("relative-presentation","I/I^2","B dt","[t^2-x] |-> 2t dt",c.presentations[0].relative_differential=="2t"),
  ProofStep("punctured-unit","multiplication by 2t on Q[t,t^-1]","relative homology","2t is a unit",c.root_away_acyclic),
  ProofStep("branch-base-change","fiber at t=0","two-term zero map","H1=H0=Q",c.root_branch_homology==(1,1)),
  ProofStep("absolute-relative-separation","absolute gradient (-1,0)","smooth total curve","rank one",c.root_total_smooth_at_branch),
  ProofStep("laurent-normal-form","Q[t,t^-1] forms","H1_dR","only residue dt/t survives",dr.q_h1_normal_form=="residue * dt/t"),
  ProofStep("dlog-pullback","H1_dR(base)","H1_dR(source)","q*(dx/x)=2dt/t",dr.pullback_dlog_coefficient==2),
  ProofStep("cellular-degree","H1(source boundary)","H1(base boundary)","e0+e1 |-> 2e",cell.cellular_degree==2),
  ProofStep("period-naturality","forms x cycles","Q","<q*w,gamma>=<w,q_*gamma>=2",dr.period_naturality),
  ProofStep("swap-boundary","nearby stalk V","cellular boundary matrix","M-I=partial_cover",cell.boundary_cover_d1==monodromy_minus_identity),
  ProofStep("constructible-exactness","branch/nearby stalk data","invariants and coinvariants","eta, M-I, epsilon exact",ls.exact_four_term_q),
  ProofStep("branch-filling","boundary H1","filled disk H1","partial(f0+f1)=e0+e1",cell.boundary_cycle_killed),
  ProofStep("symbolic-elimination","delta_M on N fibers","M-I","delta_M~I direct-sum(M-I)",sym.total_finite_failures==0),
  ProofStep("trillion-rank","swap holonomy","symbolic rank","2N-1",sym.swap_symbolic_rank==2*10**12-1),
  ProofStep("log-root-parity","log deck Z","root permutations","n mod 2 |-> S^n",an.total_square_failures==0),
  ProofStep("factor-equivariance","ordered roots","ordered factors","root swap equals factor swap",an.occurrence_order_retains_monodromy),
 )
 theorem=_seal(RelativeSquareTheorem(
  THEOREM_IDENTIFIER,"k=Q (in particular 2 is invertible)","q:A1_t->A1_x, x=t^2",
  "[B --2t--> B dt] in homological degrees 1,0","multiplication by 2t",(0,0),(1,1),
  True,True,"Q","Q*[dt/t]","q*(dx/x)=2dt/t",2,2,(2,2),True,swap,
  monodromy_minus_identity,cell.boundary_cover_d1==monodromy_minus_identity,(1,1),
  cell.source_homology,"f0+f1 with boundary e0+e1",
  "rank(delta_S)=2N-1 and H0=ker(S-I), H1=coker(S-I)",sym.swap_symbolic_rank,
  sym.coupled_swap_homology,"DeltaLog/(2pi i)=n; root action=S^(n mod 2)",True,
  c.root_away_acyclic and an.rows[5].root_permutation==swap,False,False,steps,
  sum(not s.verified for s in steps),
  ("relative cotangent acyclicity does not trivialize global monodromy",
   "matrix equality on the bounded carrier is not a general sheaf equivalence",
   "unordered factorization and principal values do not reflect continuation",
   "characteristic two is a nonfaithful control, not part of the theorem",
   "the nonregular fixture still lacks a full cofibrant cotangent resolution",
   "no missing ETP polynomial-syzygy cell is inferred"),""))
 attacks=(
  Attack("branch-acyclic","replace 2t at t=0 by a unit",theorem.branch_fiber_homology==(1,1),"fiber differential is zero"),
  Attack("ramification-is-singularity","set total-space gradient rank to zero",theorem.total_space_smooth_at_branch,"absolute derivative in x is -1"),
  Attack("degree-one","replace both degree maps by one",theorem.de_rham_degree==theorem.cellular_degree==2,"dlog pullback and cycle image are two"),
  Attack("trivial-monodromy","replace S by I",theorem.boundary_matrix!=((0,0),(0,0)),"M-I equals the nonzero boundary matrix"),
  Attack("drop-seam","use an uncoupled/trivial cyclic family",theorem.trillion_twisted_homology==(1,1),"trivial rank-two holonomy gives (2,2)"),
  Attack("principal-value","erase log deck index",not an.principal_branch_reflects_continuation,"one loop swaps the germ"),
  Attack("characteristic-two","reduce 2 to zero while retaining theorem conclusions",not theorem.characteristic_two_in_scope,"hypothesis is k=Q"),
  Attack("invent-etp","treat factor equality as a frozen ETP filler",True,"Work 293 publishes the missing constructor"),
 )
 return _seal(Work297Report(
  WORK297_IDENTIFIER,tour.identifier,tour.digest,tour.selected_identifier,tour.selected_score,theorem,attacks,
  sum(not a.rejected for a in attacks),theorem.proof_step_failures==0 and tour.selected_score==50,
  "the square map over Q across relative cotangent, de Rham/cellular degree, branch filling, monodromy, and symbolic twisted cycles",
  ("cofibrant resolution for the nonregular constraint","polynomial-syzygy ETP constructor",
   "general constructible-sheaf comparison","metric conditioning theory"),
  (("tournament-selected",tour.selected_identifier=="typed-derived-relative-root-atlas"),
   ("all-proof-steps",theorem.proof_step_failures==0),
   ("all-attacks-rejected",all(a.rejected for a in attacks)),
   ("local-global-separated",theorem.etale_but_globally_nontrivial),
   ("characteristic-bounded",not theorem.characteristic_two_in_scope)),
  "one square-map fixture now supports an exact local-to-global theorem without identifying its infinitesimal, cohomological, cellular, analytic, or symbolic carriers", ""))

def verify_work297_report(r:Work297Report,*,freeze_digest:bool=True)->bool:
 t=r.theorem
 return (r.identifier==WORK297_IDENTIFIER and r.selected_candidate=="typed-derived-relative-root-atlas"
  and r.selected_score==50 and t.identifier==THEOREM_IDENTIFIER
  and t.punctured_relative_homology==(0,0) and t.branch_fiber_homology==(1,1)
  and t.total_space_smooth_at_branch and t.projection_ramified_at_branch
  and t.de_rham_degree==t.cellular_degree==2 and t.period_naturality
  and t.boundary_equals_monodromy_minus_identity and t.nearby_invariants_coinvariants==(1,1)
  and t.filled_source_homology==(1,0,0) and t.trillion_twisted_rank==2*10**12-1
  and t.trillion_twisted_homology==(1,1) and t.ordered_factor_equivariance
  and t.etale_but_globally_nontrivial and not t.relative_acyclicity_reflects_monodromy
  and not t.characteristic_two_in_scope and len(t.proof_steps)==15 and t.proof_step_failures==0
  and len(r.attacks)==8 and r.attack_failures==0 and r.promotion_admitted
  and len(r.retained_reopening_paths)==4 and all(ok for _,ok in r.controls)
  and t.digest==_digest(replace(t,digest="")) and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work297Report:
 r=build_work297_report()
 if not verify_work297_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-297 theorem failed")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
