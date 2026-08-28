"""Work 313 preregistration for Branched-Cover/Hurwitz--Fox Descent."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from pathlib import Path
import hashlib,json

IDENTIFIER="Coh_poly/work313-branched-cover-hurwitz-fox-charter/v1"
EXPECTED_REPORT_DIGEST="ed31a2173f3823fbe9c5609da49093133f12809ad628e1348f4e303d05972191"
ROOT_COMMIT="66b8b6a47b602b651ce03c76f1eef86e5708f53e"
PINS=(("theory-19.md","75d9ae34e82a66faeed0790a71e0b21b197b138adbc598fae85ff98ca37155a3"),
 ("theorem-ledger-19.json","d9e3dd93f0d0c61b653fd0ecc612413226caabfcfb3fe185da786016211ebe62"),
 ("higher-degree-power-map-atlas.md","b0138588c1ee89facaf9dd0a37e8b7d2d21b40177dffbc8073cdcf2d92bbb1d6"),
 ("apoly/higher_power_degree_monodromy_theorem.py","6d539e97364f53a85916001226ed5e5b0d5963eac4ce70de7dd5200fa1da7963"))
def _root():return Path(__file__).resolve().parents[1]
def _sha(p):return hashlib.sha256((_root()/p).read_bytes()).hexdigest()
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class Interface:name:str;signature:str;law:str;nonidentity:str
INTERFACES=(
 Interface("relative-profile","f'(t) and critical local algebras","ord_c f'=e_c-1 in tame characteristic","not total-space singularity"),
 Interface("discriminant-divisor","Disc_t(f(t)-x)","ord_b Disc=sum_(f(c)=b)(e_c-1)","not ordered monodromy"),
 Interface("ordered-continuation","pi1(base minus branch values)->S_n","loop acts on ordered roots/factors","not principal values"),
 Interface("cycle-attachment","permutation cycles -> cellular disks","cycle defect=sum(length-1)","not a stalk table"),
 Interface("cut-base-local-system","cuts, chambers, seam transitions, branch stalks","restriction and gluing commute","not general sheaf theory"),
 Interface("hurwitz-fox","presentation 2-complex and Fox boundary","d1*d2=0 from product-one relation","not an ETP proof cell"),
 Interface("global-degree","periods and P1 branch divisor","sum(e_p-1)=2n-2","not local dlog constancy"),
 Interface("composition","two-stage constraints and block systems","local degrees and total degree multiply","not naive tensor monodromy"),
 Interface("metric-ad","f', inverse branches, pullback metric","inverse exponent=(e-1)/e","not homology magnitude"),
 Interface("hasse-wild","Hasse jets, inseparability, infinity","tame formulas have explicit wild boundary","not derivative-only ramification"),
 Interface("symbolic-multiseam","indexed base graph with M_i seams","product holonomy and Fox relation remain virtual","not materialized instances"),
 Interface("hurwitz-coherence","braid action on branch tuples","Hurwitz moves preserve product and cover type","not ordered-generator equality"),
 Interface("proof-admission","factor/Fourier/Fox trace -> frozen constructors","admit only exact signatures","not equality-implies-proof"))
@dataclass(frozen=True,slots=True)
class Fixture:name:str;polynomial:str;signal:str;falsifier:str
FIXTURES=(
 Fixture("identity","t","no branch and degree one","forced attachment"),
 Fixture("power-control","t^n, n=2,...,6","one finite branch profile","forget Work311 reduction"),
 Fixture("two-branch-cubic","t^3-3t","two simple finite branches generating noncyclic monodromy","force cyclic global group"),
 Fixture("colliding-chebyshev","8t^4-8t^2+1","two critical points over one branch value","one cycle per branch value"),
 Fixture("decomposable-quartic","(t^2-1)^2","imprimitive blocks and colliding values","erase intermediate cover"),
 Fixture("mixed-ramification","t^4+t^3","local degrees 3 and 2 at distinct finite values","fit only simple branching"),
 Fixture("wild-inseparable","t^p in characteristic p","derivative zero and purely inseparable","use tame monodromy cycles"),
 Fixture("artin-schreier","t^p-t in characteristic p","finite derivative unit but wild infinity","declare globally unramified"),
 Fixture("permutation-controls","identity, disconnected, repeated and conjugate tuples","cycle count and ordered/unpointed split","homology rank names ordered tuple"))
@dataclass(frozen=True,slots=True)
class Probe:work:int;name:str;target:str;stop:str
PROBES=tuple(Probe(*x) for x in (
 (313,"charter","freeze boundary","preclaim transport theorem"),(314,"profiles","critical/discriminant branch profiles","infer monodromy from multiplicity alone"),
 (315,"continuation","multi-branch EML/root/factor motion","erase paths"),(316,"attachments","cycle-type branch filling","force transitivity"),
 (317,"cut-base","finite restriction/gluing model","claim arbitrary sheaf"),(318,"fox","product-one presentation complex","omit orientation"),
 (319,"hurwitz","braid moves, coherence, proof admission","semantic equality makes proof"),(320,"global","period degree and Riemann-Hurwitz","sum only finite branches"),
 (321,"composition","constraints, blocks, wreath action","flatten intermediate cover"),(322,"metric","AD and local distortion exponents","call magnitude homology"),
 (323,"wild","Hasse and wild infinity controls","extend tame formula silently"),(324,"symbolic-tournament","multiseam scale and post-evidence comparison","cost/score before typing"),
 (325,"promotion","largest exact surviving theorem","identify carriers"),(326,"review-publication","fresh reconstruction and capstone","review imports builders")))
@dataclass(frozen=True,slots=True)
class Criterion:name:str;weight:int
CRITERIA=tuple(Criterion(*x) for x in (("typed",6),("local-profile",6),("discriminant-cycle",6),("cellular-attachment",6),("cut-gluing",5),("fox-coherence",6),("global-rh",5),("composition",5),("metric",4),("wild-boundary",5),("symbolic-scale",5),("proof-reopening",3)))
@dataclass(frozen=True,slots=True)
class Stop:name:str;trigger:str;output:str
STOPS=(Stop("no-generic-from-fixtures","symbolic local proof absent","bounded atlas only"),Stop("no-cycle-from-discriminant","only multiplicity known","cycle defect only"),
 Stop("no-sheaf-by-table","restriction/gluing not constructed","finite stalk model"),Stop("no-tame-wild-transfer","wild different not measured","publish boundary"),
 Stop("no-fox-by-product","orientation/Fox derivatives absent","group relation only"),Stop("no-etp-by-equality","signature mismatch","missing constructor"),
 Stop("no-materialization","indexed law iterates N","retain schema"),Stop("no-ontology-by-score","fatal type failure","veto candidate"))
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;root_commit:str;pins_ok:bool;interfaces:tuple;fixtures:tuple;probes:tuple;criteria:tuple;weight:int;stops:tuple
 theorem_preclaimed:bool;tournament_after_evidence:bool;failed_path_frozen:bool;rule:str;digest:str
def build_report():return _seal(Report(IDENTIFIER,ROOT_COMMIT,all(_sha(p)==h for p,h in PINS),INTERFACES,FIXTURES,PROBES,CRITERIA,sum(x.weight for x in CRITERIA),STOPS,False,True,False,"freeze evidence, not ontology",""))
def verify(r,freeze_digest=True):return (r.identifier==IDENTIFIER and r.pins_ok and len(r.interfaces)==13 and len(r.fixtures)==9 and tuple(x.work for x in r.probes)==tuple(range(313,327)) and r.weight==62 and len(r.stops)==8 and not r.theorem_preclaimed and r.tournament_after_evidence and not r.failed_path_frozen and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest):raise AssertionError("Work 313 charter")
 return r
