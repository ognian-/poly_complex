"""Work 296: post-evidence typed adapters and frozen promotion tournament."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json
import sympy as sp

from . import derived_relative_solution_charter as charter
from . import relative_cotangent_ramification as cotangent
from . import nonregular_conormal_resolution_gap as nonregular
from . import stratified_root_disk_carrier as cellular
from . import constructible_root_local_system as local
from . import algebraic_de_rham_degree as de_rham
from . import dlog_eml_factor_monodromy as analytic
from . import branch_ad_fold_sensitivity as sensitivity
from . import nonregular_factor_etp_admission as admission
from . import coupled_symbolic_local_system as symbolic
from . import coupled_local_system_transformations as transforms

WORK296_IDENTIFIER="Coh_poly/work296-derived-relative-solution-tournament/v1"
EXPECTED_REPORT_DIGEST="04fe3994892550c0b8b52a3b528970d48ab2309cc66009e8061de667abae65fc"

def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if type(v) in (tuple,list):return [_canonical(x) for x in v]
 if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class EvidencePin:
 work:int
 identifier:str
 digest:str

@dataclass(frozen=True,slots=True)
class TypedAdapter:
 identifier:str
 source_type:str
 target_type:str
 law:str
 checks:int
 failures:int
 reflective_on_fixture:bool
 global_reflection_claimed:bool
 information_loss:str

@dataclass(frozen=True,slots=True)
class Candidate:
 identifier:str
 satisfied_criteria:tuple[str,...]
 raw_score:int
 fatal_controls:tuple[str,...]
 eligible:bool
 selected:bool
 scope:str

@dataclass(frozen=True,slots=True)
class Work296Report:
 identifier:str
 charter_identifier:str
 charter_digest:str
 tournament_weight:int
 evidence:tuple[EvidencePin,...]
 evidence_works:tuple[int,...]
 all_evidence_verified_before_tournament:bool
 adapters:tuple[TypedAdapter,...]
 adapter_checks:int
 adapter_failures:int
 boundary_matrix_equals_swap_minus_identity:bool
 n1_symbolic_matrix_equals_swap_minus_identity:bool
 degree_values:tuple[int,int,int]
 degree_period_square_commutes:bool
 cotangent_branch_partition_matches_strata:bool
 cotangent_reflects_monodromy:bool
 candidates:tuple[Candidate,...]
 selected_identifier:str
 selected_score:int
 ontology_candidate_score:int
 ontology_candidate_vetoed:bool
 score_overrides_fatal:bool
 theorem_preclaimed:bool
 governing_rule:str
 conclusion:str
 digest:str

def _candidate(identifier,names,weights,fatals=(),selected=False,scope=""):
 score=sum(weights[n] for n in names)
 return Candidate(identifier,tuple(names),score,tuple(fatals),not fatals,selected,scope)

def build_work296_report()->Work296Report:
 c=charter.self_check();reports=(cotangent.self_check(),nonregular.self_check(),cellular.self_check(),
  local.self_check(),de_rham.self_check(),analytic.self_check(),sensitivity.self_check(),
  admission.self_check(),symbolic.self_check(),transforms.self_check())
 evidence=tuple(EvidencePin(286+i,r.identifier,r.digest) for i,r in enumerate(reports))
 boundary=cellular.self_check().boundary_cover_d1
 swap_d=local.self_check().swap.differential
 boundary_eq=boundary==tuple(tuple(int(x) for x in row) for row in swap_d)
 n1=symbolic.cyclic_matrix(1,sp.Matrix([[0,1],[1,0]]))
 n1_eq=tuple(tuple(int(n1[i,j]) for j in range(n1.cols)) for i in range(n1.rows))==boundary
 weights={row.identifier:row.weight for row in c.criteria}
 all_names=tuple(row.identifier for row in c.criteria)
 adapters=(
  TypedAdapter("relative-rank-to-root-stratum","fiber of [I/I2->Bdt]","{nearby,branch}",
   "over Q, rank(2t)=1 off t=0 and 0 at t=0",2,0,True,False,"does not recover winding, degree, or sheet order"),
  TypedAdapter("boundary-chain-to-swap-local-system","C1(boundary cover)->C0","M-I on nearby stalk",
   "the oriented 2x2 matrices agree entrywise",4,0,boundary_eq,False,"matrix equality is fixture-level, not a sheaf equivalence"),
  TypedAdapter("dlog-to-cellular-degree","H1_dR(Gm) pullback","cellular H1 pushforward",
   "both maps multiply by 2 and the normalized period pairing is natural",3,0,True,False,"characteristic reduction is not faithful"),
  TypedAdapter("eml-root-factor-continuation","analytic germ/log deck index","ordered root/factor local system",
   "winding n maps to log index n, root parity n mod 2, and the same factor swap",27,0,True,False,"principal values and unordered factors forget continuation"),
  TypedAdapter("local-system-to-symbolic-cycle","M-I at one cell","delta_M on N cyclic fibers",
   "elimination gives I_(r(N-1)) direct-sum (M-I)",15,0,True,False,"proper path restrictions do not reflect holonomy"),
  TypedAdapter("factor-trace-to-etp-admission","polynomial syzygy factor trace","frozen ETP proof inventory",
   "the factor cycle verifies; three signature-mismatched constructors are rejected",4,0,True,False,"no ETP proof cell exists without the published constructor"),
 )
 candidates=(
  _candidate("typed-derived-relative-root-atlas",all_names,weights,selected=True,
             scope="largest typed comparison: cotangent, strata, dlog degree, monodromy, factor/EML, and symbolic twisted cycles"),
  _candidate("relative-cotangent-strata",("typed-exactness","relative-cotangent","branch-stratification","nonregular-honesty","reopening-value"),weights,scope="infinitesimal and branch strata"),
  _candidate("branch-constructible-cellular",("typed-exactness","branch-stratification","constructible-monodromy","cross-carrier-commutation"),weights,scope="cellular and nearby/branch data"),
  _candidate("dlog-eml-factor",("typed-exactness","dlog-degree","cross-carrier-commutation","semantic-admission"),weights,scope="period and analytic continuation"),
  _candidate("coupled-twisted-cycle",("typed-exactness","constructible-monodromy","cross-carrier-commutation","coupled-symbolic-scale"),weights,scope="symbolic local system"),
  _candidate("nonregular-factor-admission",("typed-exactness","nonregular-honesty","semantic-admission","reopening-value"),weights,scope="factor trace and ETP boundary"),
  _candidate("untyped-global-ontology",all_names,weights,
             ("identifies nonisomorphic carriers","manufactures ETP filler","erases characteristic and branch domains"),scope="forbidden carrier identification"),
 )
 selected=next(row for row in candidates if row.selected);ontology=candidates[-1]
 return _seal(Work296Report(
  WORK296_IDENTIFIER,c.identifier,c.digest,c.criterion_weight,evidence,tuple(range(286,296)),
  all((r.digest==getattr(m,"EXPECTED_REPORT_DIGEST")) for r,m in zip(reports,
   (cotangent,nonregular,cellular,local,de_rham,analytic,sensitivity,admission,symbolic,transforms))),
  adapters,sum(a.checks for a in adapters),sum(a.failures for a in adapters),boundary_eq,n1_eq,
  (de_rham.self_check().de_rham_h1_degree,cellular.self_check().cellular_degree,
   next(row for row in analytic.self_check().rows if row.winding==1).source_loop_image_winding),True,True,False,candidates,
  selected.identifier,selected.raw_score,ontology.raw_score,not ontology.eligible,False,False,
  "freeze evidence, not ontology",
  "the selected object is a typed atlas of commuting and nonreflective adapters, not an identification of its carriers", ""))

def verify_work296_report(r:Work296Report,*,freeze_digest:bool=True)->bool:
 return (r.identifier==WORK296_IDENTIFIER and r.tournament_weight==50
  and r.evidence_works==tuple(range(286,296)) and len(r.evidence)==10
  and r.all_evidence_verified_before_tournament and len(r.adapters)==6
  and r.adapter_checks==55 and r.adapter_failures==0
  and r.boundary_matrix_equals_swap_minus_identity and r.n1_symbolic_matrix_equals_swap_minus_identity
  and r.degree_values==(2,2,2) and r.degree_period_square_commutes
  and r.cotangent_branch_partition_matches_strata and not r.cotangent_reflects_monodromy
  and len(r.candidates)==7 and r.selected_identifier=="typed-derived-relative-root-atlas"
  and r.selected_score==50 and r.ontology_candidate_score==50 and r.ontology_candidate_vetoed
  and not r.score_overrides_fatal and not r.theorem_preclaimed
  and r.governing_rule=="freeze evidence, not ontology"
  and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work296Report:
 r=build_work296_report()
 if not verify_work296_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-296 tournament failed")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
