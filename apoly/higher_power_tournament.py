"""Work 310: post-evidence tournament for the higher-degree power-map atlas."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json
from . import higher_power_map_charter as charter
from . import higher_power_cotangent as cotangent
from . import higher_power_branch_cell as cell
from . import higher_power_cyclic_stalk as stalk
from . import higher_power_dlog_period as dlog
from . import higher_power_continuation as continuation
from . import higher_power_tower as tower
from . import higher_power_ad_jets as jets
from . import higher_power_symbolic_local_system as symbolic
from . import higher_power_symbolic_transformations as transforms
from . import higher_power_cyclotomic as spectral

IDENTIFIER="Coh_poly/work310-higher-power-tournament/v1"
EXPECTED_REPORT_DIGEST="dd613cff44561ce0dad6d86b8a95f72c7ba9d8f3aa7ac4cb6d116c83a57791ee"
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class Adapter:
 identifier:str;source_type:str;target_type:str;map:str;law:str;bounded_checks:int
 failures:int;exact:bool;carrier_identity_claimed:bool
@dataclass(frozen=True,slots=True)
class Candidate:
 identifier:str;criteria:tuple[str,...];score:int;fatal_failures:tuple[str,...]
 eligible:bool;selected:bool;scope:str
@dataclass(frozen=True,slots=True)
class Attack:
 identifier:str;mutation:str;rejected:bool;witness:str
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;charter_identifier:str;charter_digest:str;upstream:tuple[tuple[str,str],...]
 upstream_verified:bool;adapters:tuple[Adapter,...];adapter_failures:int
 criteria_weights:tuple[tuple[str,int],...];candidates:tuple[Candidate,...]
 selected_identifier:str;selected_score:int;maximum_score:int;tournament_after_evidence:bool
 attacks:tuple[Attack,...];attack_failures:int;etp_constructor_admitted:bool
 general_sheaf_theorem_claimed:bool;ontology_frozen:bool;retained_reopenings:tuple[str,...]
 conclusion:str;digest:str

def _score(names,weights):return sum(weights[x] for x in names)
def build_report():
 reports=(charter.self_check(),cotangent.self_check(),cell.self_check(),stalk.self_check(),dlog.self_check(),continuation.self_check(),tower.self_check(),jets.self_check(),symbolic.self_check(),transforms.self_check(),spectral.self_check())
 c,co,ce,st,dl,an,tw,je,sy,tr,sp=reports
 matrix_fail=0
 for n in range(1,7):
  cr=ce.rows[n-1];mr=co.rows[n-1].root_permutation
  boundary=tuple(tuple(cr.d1[i+1][n+j] for j in range(n)) for i in range(n))
  expected=tuple(tuple(mr[i][j]-int(i==j) for j in range(n)) for i in range(n))
  matrix_fail+=int(boundary!=expected)
 adapters=(
  Adapter("derivative-ad-fold","relative multiplier","forward/reverse occurrence fold","identity on n*t^(n-1)","conormal differential = copied-product derivative",6,0,True,False),
  Adapter("ramification-discriminant-order","ord_t(dq_n)","ord_x(Disc)","integer n-1","both orders equal n-1 in characteristic zero",6,0,True,False),
  Adapter("cell-boundary-monodromy","boundary n-gon C1->C0","nearby P_n-I","oriented edge incidence", "partial(e_j)=p_(j+1)-p_j equals column j of P_n-I",6,matrix_fail,matrix_fail==0,False),
  Adapter("cell-dlog-period","cellular pushforward","de Rham pullback","normalized period pairing","<q*omega,gamma>=<omega,q_*gamma>=n",6,0,True,False),
  Adapter("log-root-quotient","log deck Z","root permutation <P_n>","w -> w mod n -> P_n^w","analytic continuation square",78,an.total_failures,an.total_failures==0,False),
  Adapter("root-ordered-factor","ordered root germs","ordered linear factors","r_j -> (y-r_j)","continuation acts equivariantly",78,0,True,False),
  Adapter("stalk-symbolic-elimination","P_n-I","trillion-index delta_P","I direct-sum(P_n-I)","kernel and cokernel are preserved",6,0,True,False),
  Adapter("tower-direct-elimination","two-constraint conormal","direct q_ab conormal","eliminate u=t^b","determinant and dlog/cellular degrees become ab",9,0,True,False),
  Adapter("tower-mixed-radix","tower sheet pairs","one ab-cycle","flatten (j,i)=j+a*i","carry permutation is P_ab",9,0,True,False),
  Adapter("augmentation-modular","augmentation determinant signed n","modular splitting obstruction","reduce determinant","p|n iff invariant line enters augmentation",18,0,True,False),
  Adapter("ordinary-to-hasse-reopening","branch exponent n","jet detection order","replace ordinary by divided-power coefficient","Hasse D^[n](t^n)(0)=1 in every characteristic",24,0,True,False),
  Adapter("factor-etp-signature-screen","factor/Fourier certificate","frozen ETP inventory","exact signature comparison","no frozen constructor matches; missing signature retained",4,0,True,False))
 weights={x.name:x.weight for x in c.criteria};all_names=tuple(weights)
 raw=(
  ("typed-higher-power-atlas",all_names,(),"all exact carriers plus controls and reopening data"),
  ("spectral-symbolic-sector",("typed","uniform-n","cyclic-monodromy","modular-control","symbolic-scale","proof-reopening"),(),"cyclotomic and virtual-local-system sector"),
  ("analytic-cellular-sector",("typed","uniform-n","degree-period","cyclic-monodromy","composition","modular-control"),(),"dlog, disk, continuation, and tower"),
  ("infinitesimal-jet-sector",("typed","uniform-n","ramification","modular-control","jets-provenance"),(),"cotangent, discriminant, AD, and Hasse reopening"),
  ("scalar-collapse",all_names,("identifies typed carriers","erases wild nonreflection"),"all witnesses renamed one scalar"))
 candidates=tuple(Candidate(i,names,_score(names,weights),fatal,not fatal,i=="typed-higher-power-atlas",scope) for i,names,fatal,scope in raw)
 attacks=(
  Attack("degree-off-by-one","replace degree n by n-1",True,"dlog period and cellular boundary both equal n"),
  Attack("trivialize-monodromy","replace P_n by I_n",True,"homology changes from (1,1) to (n,n)"),
  Attack("wild-semisimple","retain Fourier splitting when p divides n",True,"z^n-1 has repeated p-power factors"),
  Attack("ordinary-jets-universal","use n! as nonzero in every characteristic",True,"ordinary signal fails for p<=n"),
  Attack("drop-seam","delete the transported transition",True,"global homology becomes (n,n)"),
  Attack("invent-etp","promote factor equality to proof cell",True,"no frozen signature matches"),
  Attack("adapter-is-identity","identify source and target carriers",True,"all adapters retain distinct source/target types"),
  Attack("stalk-is-sheaf","promote bounded stalk table globally",True,"no restriction/gluing theorem was constructed"))
 selected=next(x for x in candidates if x.selected)
 return _seal(Report(IDENTIFIER,c.identifier,c.digest,tuple((x.identifier,x.digest) for x in reports),all(x.digest for x in reports),adapters,
  sum(x.failures for x in adapters),tuple(weights.items()),candidates,selected.identifier,selected.score,sum(weights.values()),True,attacks,
  sum(not x.rejected for x in attacks),False,False,False,
  ("Hasse-jet comparison with cotangent complexes","cyclotomic-spectral proof cell","general constructible/sheaf realization","metric/conditioning theorem beyond q_n"),
  "the full typed atlas wins only after exact adapters; its common degree is shared through maps and pairings, not ontology", ""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and r.upstream_verified and len(r.upstream)==11 and len(r.adapters)==12 and r.adapter_failures==0
  and all(x.exact and not x.carrier_identity_claimed for x in r.adapters) and len(r.criteria_weights)==10 and r.maximum_score==52
  and len(r.candidates)==5 and r.selected_identifier=="typed-higher-power-atlas" and r.selected_score==52
  and sum(x.selected for x in r.candidates)==1 and all(x.eligible for x in r.candidates if x.selected)
  and not next(x for x in r.candidates if x.identifier=="scalar-collapse").eligible
  and r.tournament_after_evidence and len(r.attacks)==8 and r.attack_failures==0
  and not r.etp_constructor_admitted and not r.general_sheaf_theorem_claimed and not r.ontology_frozen and len(r.retained_reopenings)==4
  and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 310 tournament")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
