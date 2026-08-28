"""Work 309: cyclotomic/Fourier decomposition and an honest ETP boundary."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from pathlib import Path
import hashlib,json
from .higher_power_cotangent import discriminant_coefficient

IDENTIFIER="Coh_poly/work309-higher-power-cyclotomic/v1"
EXPECTED_REPORT_DIGEST="9e684761e3e9a52a95ee37ae0eaa21b2b0342137e033c94fc526949797dad109"
PINS=(("apoly/nonregular_factor_etp_admission.py","d359a99002e756e91c6f95efd35e0d97480a731fdda505ad13cbeda32c9a3e88"),
 ("apoly/factor_etp_conormal_adapter.py","bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"),
 ("apoly/taylor_etp_higher_proof.py","1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b"),
 ("apoly/etp_correction_cells.py","659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"))
def _root():return Path(__file__).resolve().parents[1]
def _sha(p):return hashlib.sha256((_root()/p).read_bytes()).hexdigest()
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def divisors(n):return tuple(d for d in range(1,n+1) if n%d==0)
def phi(n):return sum(1 for j in range(1,n+1) if __import__("math").gcd(j,n)==1)
def valuation(n,p):
 s=0
 while n%p==0:s+=1;n//=p
 return s,n

@dataclass(frozen=True,slots=True)
class FourierRow:
 n:int;cyclotomic_divisors:tuple[int,...];cyclotomic_dimensions:tuple[int,...]
 dimensions_sum:int;fourier_eigenvalue_indices:tuple[int,...];invariant_index:int
 unique_invariant_dimension:int;augmentation_dimension:int;augmentation_determinant:int
 discriminant_at_x1:int;absolute_discriminant_is_augmentation_det_power:bool
@dataclass(frozen=True,slots=True)
class ModularRow:
 n:int;characteristic:int;p_adic_exponent:int;tame_part:int;repeated_factor_power:int
 factor_law:str;squarefree:bool;semisimple_over_splitting_field:bool
 invariant_dimension:int;invariant_line_inside_augmentation:bool
 augmentation_determinant_zero:bool;generalized_block_length_at_one:int
@dataclass(frozen=True,slots=True)
class AdmissionAttempt:
 identifier:str;frozen_signature:str;required_signature:str;exact_signature_match:bool;admitted:bool;rejection:str
@dataclass(frozen=True,slots=True)
class MissingConstructor:
 identifier:str;role:str;required_fields:tuple[str,...];verification_laws:tuple[str,...];supplied_now:bool
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;pins:tuple;source_pins_ok:bool;factor_law:str;fourier_law:str
 rows:tuple[FourierRow,...];modular_rows:tuple[ModularRow,...]
 unique_homology_sector:str;integral_modular_bridge:str;plain_factor_certificate_admitted:bool
 attempts:tuple[AdmissionAttempt,...];missing:MissingConstructor;native_factor_proof_admitted:bool
 etp_proof_admitted:bool;proof_meaning_manufactured:bool;nonclaims:tuple[str,...];digest:str

def _fourier(n):
 ds=divisors(n);det=(-1)**(n-1)*n;disc=discriminant_coefficient(n)
 return FourierRow(n,ds,tuple(phi(d) for d in ds),sum(phi(d) for d in ds),tuple(range(n)),0,1,n-1,det,disc,abs(disc)==abs(det)**n)
def _mod(n,p):
 s,m=valuation(n,p);power=p**s;wild=s>0
 return ModularRow(n,p,s,m,power,f"z^{n}-1=(z^{m}-1)^{power} in characteristic {p}",not wild,not wild,1,wild,wild,power if wild else 1)
def build_report():
 rows=tuple(_fourier(n) for n in range(1,7));mods=tuple(_mod(n,p) for n in range(1,7) for p in (2,3,5))
 required="ordered cyclotomic factors + Fourier basis + diagonalization + augmentation determinant + modular specialization"
 attempts=(
  AdmissionAttempt("work293-polynomial-syzygy","sum_i a_i f_i=0 with occurrence addresses",required,False,False,"a product/diagonalization certificate is not a syzygy boundary"),
  AdmissionAttempt("work236-factor-Q","parallel dg-chain routes with a Q correction",required,False,False,"no parallel routes or homotopy Q are present"),
  AdmissionAttempt("work262-taylor-rewrite4","four-generator Taylor weighted shell",required,False,False,"cyclotomic factors do not have the Taylor subset signature"),
  AdmissionAttempt("work224-correction","declared rewrite:2/3 chain-homotopy boundary",required,False,False,"spectral equality supplies no declared ETP derivation paths"))
 missing=MissingConstructor("missing/cyclotomic-spectral-proof-cell/v1","factor-spectrum:2",
  ("coefficient field","ordered factors","primitive-root choice","Fourier basis","augmentation lattice","specialization characteristic","declaration","child traces"),
  ("factor product exact","Fourier matrix invertible","P F=F diag(zeta^j)","augmentation determinant is signed n","wild factor multiplicity certified","children and declaration verify"),False)
 return _seal(Report(IDENTIFIER,PINS,all(_sha(p)==h for p,h in PINS),
  "z^n-1=product_(d|n) Phi_d(z); over a splitting field it is product_j(z-zeta_n^j)",
  "F^(-1)P_n F=diag(1,zeta_n,...,zeta_n^(n-1))",rows,mods,
  "over characteristic zero only the Phi_1=(z-1) sector contributes ker/coker(P_n-I)",
  "det((P_n-I)|augmentation)=(-1)^(n-1)n; modulo p|n the invariant line enters augmentation and the complement stops splitting",
  True,attempts,missing,False,False,False,
  ("Fourier diagonalization over characteristic zero does not survive as a semisimple decomposition when p divides n",
   "the unique ordinary homology sector does not erase modular generalized eigenvectors",
   "a checked polynomial factorization is not automatically a proof-relevant ETP cell",
   "discriminant magnitude, augmentation determinant, and degree share n but retain different signs and types"),""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and r.source_pins_ok and len(r.rows)==6 and len(r.modular_rows)==18
  and all(x.dimensions_sum==x.n and x.unique_invariant_dimension==1 and x.augmentation_dimension==x.n-1 for x in r.rows)
  and all(x.augmentation_determinant==(-1)**(x.n-1)*x.n and x.absolute_discriminant_is_augmentation_det_power for x in r.rows)
  and all(x.squarefree==(x.p_adic_exponent==0) and x.semisimple_over_splitting_field==x.squarefree for x in r.modular_rows)
  and all(x.invariant_line_inside_augmentation==x.augmentation_determinant_zero==(x.p_adic_exponent>0) for x in r.modular_rows)
  and all(x.generalized_block_length_at_one==x.repeated_factor_power for x in r.modular_rows)
  and r.plain_factor_certificate_admitted and len(r.attempts)==4 and not any(x.exact_signature_match or x.admitted for x in r.attempts)
  and not r.missing.supplied_now and not r.native_factor_proof_admitted and not r.etp_proof_admitted and not r.proof_meaning_manufactured
  and len(r.nonclaims)==4 and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 309 cyclotomic")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
