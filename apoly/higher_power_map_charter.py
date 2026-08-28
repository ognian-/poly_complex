"""Work 299 preregistration for Higher-Degree Power Maps."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from pathlib import Path
import hashlib,json

IDENTIFIER="Coh_poly/work299-higher-power-map-charter/v1"
EXPECTED_REPORT_DIGEST="da9712bad5679c70b9bafa13643330b2d5a32e75dd1043aa55e10875150fd3ee"
ROOT_COMMIT="52ad19f0186dfed82cbf5364add2999fbde919c3"
PINS=(("theory-18.md","52bf1b32ab8e927213d78658d3d79f1469a8557525f19c78bdb3b5b35ef86536"),
 ("theorem-ledger-18.json","0ced5b1d5c66609ffe5dbadf7d4ae80ac0781eb38a88a4dca9aae46968ace98e"),
 ("derived-relative-solution-atlas.md","6bdba6f2384b252e56a32ddf4dfbbfccdf5433a2a483e84f3b3039f4de5db182"),
 ("apoly/derived_relative_square_theorem.py","b5f5e29342b7d0e97cfb8ef55643d546a4432e375853272bcdff84f0e95b1673"))
def _root():return Path(__file__).resolve().parents[1]
def _sha(p):return hashlib.sha256((_root()/p).read_bytes()).hexdigest()
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if type(v) in (tuple,list):return [_canonical(x) for x in v]
 if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode()).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
@dataclass(frozen=True,slots=True)
class Interface: name:str; signature:str; law:str; nonidentity:str
INTERFACES=(
 Interface("relative","L_(B/A)","[B --n*t^(n-1)--> Bdt]","not absolute singularity"),
 Interface("factor-discriminant","ordered roots -> polynomial","cyclic action preserves product","not unordered monodromy"),
 Interface("cellular","C_*(D_n)->C_*(D_1)","chain map of degree n","not de Rham pullback"),
 Interface("nearby-branch","(k^n,k,P_n,eta,epsilon)","P eta=eta; epsilon P=epsilon","not general sheaf theory"),
 Interface("dlog-period","H1_dR x H1_cell->k","q_n*dlog=n*dlog","not faithful in every characteristic"),
 Interface("continuation","pi1(C*)-><P_n>","w |-> P_n^(w mod n)","not principal value"),
 Interface("tower-system","q_a o q_b=q_ab","determinant and degrees multiply","not syntactic identity"),
 Interface("jet-profile","j^r(t^n) at 0","first nonzero derivative has order n in char0","not cotangent homology"),
 Interface("symbolic-holonomy","delta_M on (Z/N;V)","delta~I direct_sum(M-I)","not materialized instances"))
@dataclass(frozen=True,slots=True)
class Fixture: name:str; datum:str; signal:str; falsifier:str
FIXTURES=(
 Fixture("degree-panel","n=1,...,6 over Q","uniform n-law","one fitted formula fails another n"),
 Fixture("identity","n=1","no branch and degree one","forced branch cell"),
 Fixture("tame","(n,p)=(3,2),(2,3),(4,3)","n remains nonzero","characteristic ignored"),
 Fixture("wild","(n,p)=(2,2),(3,3),(6,2),(6,3)","derivative vanishes","separable claim"),
 Fixture("trivial-cover","P=I_n","H0=H1=k^n","fiber count called connectedness"),
 Fixture("disconnected-permutation","multiple cycles","homology rank equals cycle count","called one cyclic cover"),
 Fixture("composition","(a,b)=(2,2),(2,3),(3,2),(3,3)","degrees and ramification compose","tower data erased"))
@dataclass(frozen=True,slots=True)
class Probe: work:int; name:str; target:str; stop:str
PROBES=tuple(Probe(*x) for x in (
 (299,"charter","freeze boundary","preclaim theorem"),(300,"cotangent-discriminant","uniform differential and discriminant","erase characteristic"),
 (301,"cellular","n-fold branch filling","omit attachment"),(302,"nearby-branch","regular cyclic representation","claim general sheaf"),
 (303,"dlog","degree-period comparison","ignore coefficient map"),(304,"continuation","EML/root/factor cyclic squares","globalize branch"),
 (305,"tower","two-constraint composition system","infer from scalar equality"),(306,"jets-ad","ramification jet and folds","equate homology with conditioning"),
 (307,"symbolic","trillion-index P_n family","materialize ambient"),(308,"transformations","typed schedule/extraction","cost before typing"),
 (309,"cyclotomic","Fourier/factor/modular probe","claim modular semisimplicity"),(310,"tournament","post-evidence comparison","score beats fatal"),
 (311,"promotion","largest surviving theorem","identify carriers"),(312,"review-publication","fresh reconstruction and capstone","review imports builders")))
@dataclass(frozen=True,slots=True)
class Criterion: name:str; weight:int
CRITERIA=tuple(Criterion(*x) for x in (("typed",6),("uniform-n",6),("ramification",6),("degree-period",6),("cyclic-monodromy",5),("composition",5),("modular-control",5),("jets-provenance",4),("symbolic-scale",5),("proof-reopening",4)))
@dataclass(frozen=True,slots=True)
class Stop: name:str; trigger:str; output:str
STOPS=(Stop("no-generic-from-panel","symbolic proof absent","bounded panel only"),Stop("no-wild-reflection","p divides n","publish inseparability"),
 Stop("no-sheaf-by-stalks","only bounded data","retain stalk model"),Stop("no-etp-by-equality","signature missing","publish missing constructor"),
 Stop("no-materialization","law iterates N","retain schema"),Stop("no-ontology-by-score","fatal fails","veto candidate"))
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str; root_commit:str; pins_ok:bool; interfaces:tuple; fixtures:tuple; probes:tuple; criteria:tuple; weight:int; stops:tuple
 theorem_preclaimed:bool; tournament_after_evidence:bool; failed_path_frozen:bool; rule:str; digest:str
def build_report():return _seal(Report(IDENTIFIER,ROOT_COMMIT,all(_sha(p)==h for p,h in PINS),INTERFACES,FIXTURES,PROBES,CRITERIA,sum(x.weight for x in CRITERIA),STOPS,False,True,False,"freeze evidence, not ontology",""))
def verify(r,freeze=True):return (r.identifier==IDENTIFIER and r.pins_ok and len(r.interfaces)==9 and len(r.fixtures)==7 and tuple(x.work for x in r.probes)==tuple(range(299,313)) and r.weight==52 and len(r.stops)==6 and not r.theorem_preclaimed and r.tournament_after_evidence and not r.failed_path_frozen and r.digest==_digest(replace(r,digest="")) and (not freeze or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(freeze=True):
 r=build_report()
 if not verify(r,freeze):raise AssertionError("Work299 charter")
 return r
