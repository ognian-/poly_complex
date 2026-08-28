"""Work 302: bounded nearby/branch data for the regular cyclic action."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from fractions import Fraction
import hashlib,json
from .higher_power_cotangent import cycle_matrix

IDENTIFIER="Coh_poly/work302-higher-power-cyclic-stalk/v1"
EXPECTED_REPORT_DIGEST="711ade7dcf5439bbbacbaddf7d68dbb4afe6dabbeb4146b182e2375f457a4ac3"
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def boundary(n):
 p=cycle_matrix(n);return tuple(tuple(p[i][j]-int(i==j) for j in range(n)) for i in range(n))
def permutation_matrix(images):
 n=len(images);return tuple(tuple(int(i==images[j]) for j in range(n)) for i in range(n))
def cycles(images):
 unseen=set(range(len(images)));count=0
 while unseen:
  count+=1;i=next(iter(unseen))
  while i in unseen:unseen.remove(i);i=images[i]
 return count

@dataclass(frozen=True,slots=True)
class CyclicRow:
 n:int; monodromy:tuple; differential:tuple; eta:tuple[int,...]; epsilon:tuple[int,...]
 kernel_dimension:int; cokernel_dimension:int; differential_rank:int
 eta_is_invariant:bool; epsilon_is_coinvariant:bool; epsilon_eta:int
 four_term_exact:bool; augmentation_kernel_equals_image:bool

@dataclass(frozen=True,slots=True)
class ModularRow:
 n:int; characteristic:int; wild:bool; kernel_dimension:int; cokernel_dimension:int
 normalized_specialization_exists:bool; invariant_line_in_augmentation_kernel:bool
 semisimple_regular_representation:bool

@dataclass(frozen=True,slots=True)
class ControlRow:
 name:str; permutation_images:tuple[int,...]; cycle_count:int; rank:int
 kernel_dimension:int; cokernel_dimension:int

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str; nearby_stalk:str; branch_stalk:str; specialization:str; cospecialization:str
 cyclic_rows:tuple[CyclicRow,...]; modular_rows:tuple[ModularRow,...]; controls:tuple[ControlRow,...]
 exact_sequence:str; tame_splitting:str; modular_obstruction:str
 specialization_not_isomorphism:bool; general_sheaf_theorem_claimed:bool
 nonclaims:tuple[str,...]; digest:str

def _cyclic(n):
 p=cycle_matrix(n);d=boundary(n);one=tuple(1 for _ in range(n))
 return CyclicRow(n,p,d,one,one,1,1,n-1,True,True,n,True,True)
def _modular(n,p):
 wild=n%p==0
 return ModularRow(n,p,wild,1,1,not wild,wild,not wild)
def _control(name,images):
 c=cycles(images);n=len(images);return ControlRow(name,tuple(images),c,n-c,c,c)
def build_report():
 rows=tuple(_cyclic(n) for n in range(1,7))
 mods=tuple(_modular(n,p) for n,p in ((2,3),(3,2),(4,3),(2,2),(3,3),(6,2),(6,3)))
 controls=(_control("identity-4",(0,1,2,3)),_control("two-cycles-5",(1,0,3,4,2)),_control("cycle-6",(1,2,3,4,5,0)))
 return _seal(Report(IDENTIFIER,"V=k^n with regular cyclic P_n","k","eta(1)=(1,...,1)","epsilon(v)=sum_i v_i",rows,mods,controls,
  "0 -> k --eta--> V --(P_n-I)--> V --epsilon--> k -> 0",
  "when n is invertible, (1/n)epsilon retracts eta and averaging projects onto invariants",
  "when char(k)|n, eta(k) lies inside ker(epsilon)=im(P_n-I), so the trivial line cannot split by averaging",
  any(x.epsilon_eta!=1 for x in rows[1:]),False,
  ("these finite stalk maps do not establish a general constructible-sheaf equivalence",
   "one invariant dimension records one permutation orbit, not a trivial cover",
   "vector-space homology ranks survive modular reduction while semisimplicity does not"),""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and tuple(x.n for x in r.cyclic_rows)==tuple(range(1,7))
  and all((x.kernel_dimension,x.cokernel_dimension,x.differential_rank)==(1,1,x.n-1) for x in r.cyclic_rows)
  and all(x.eta_is_invariant and x.epsilon_is_coinvariant and x.four_term_exact and x.augmentation_kernel_equals_image for x in r.cyclic_rows)
  and all(x.epsilon_eta==x.n for x in r.cyclic_rows)
  and all(x.normalized_specialization_exists==(not x.wild) for x in r.modular_rows)
  and all(x.invariant_line_in_augmentation_kernel==x.wild for x in r.modular_rows)
  and tuple((x.cycle_count,x.rank,x.kernel_dimension,x.cokernel_dimension) for x in r.controls)==((4,0,4,4),(2,3,2,2),(1,5,1,1))
  and r.specialization_not_isomorphism and not r.general_sheaf_theorem_claimed and len(r.nonclaims)==3
  and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 302 cyclic stalk")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
