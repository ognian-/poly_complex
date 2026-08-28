"""Work 293: bounded factor trace and honest ETP admission boundary.

The nonregular syzygy has a native polynomial/factor trace.  The frozen ETP
constructors, however, have different boundary signatures.  This module
records the successful factor adapter and the precise missing ETP constructor
without manufacturing a proof cell from semantic equality.
"""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from pathlib import Path
import hashlib,json
import sympy as sp

WORK293_IDENTIFIER="Coh_poly/work293-nonregular-factor-etp-admission/v1"
EXPECTED_REPORT_DIGEST="a5d9aa16261de98516c0ccbdaf1efbb0a9e03f40d680a901f5361f28090870e1"
SOURCE_PINS=(
 ("apoly/nonregular_conormal_resolution_gap.py","08d9a367c9c35b87d50548cdd44a02aef9d015c9311bb51e6954921ac92bb9c4"),
 ("apoly/etp_correction_cells.py","659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"),
 ("apoly/factor_etp_conormal_adapter.py","bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"),
 ("apoly/taylor_etp_higher_proof.py","1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b"),
)

def _root():return Path(__file__).resolve().parents[1]
def _sha(p):return hashlib.sha256((_root()/p).read_bytes()).hexdigest()
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,sp.Basic):return str(v)
 if type(v) in (tuple,list):return [_canonical(x) for x in v]
 if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))

@dataclass(frozen=True,slots=True)
class FactorSyzygyTrace:
 identifier:str
 coefficient_ring:str
 boundary_generators:tuple[str,str]
 coefficient_vector:tuple[str,str]
 occurrence_addresses:tuple[str,...]
 expanded_contributions:tuple[str,str]
 common_normal_form:str
 signed_residual:str
 boundary_comparison:str
 primitive_not_boundary_reason:str
 cycle_exact:bool
 boundary_factor_exact:bool
 primitive_nondivisibility_exact:bool
 admitted_as_factor_trace:bool
 admitted_as_etp_cell:bool
 digest:str

@dataclass(frozen=True,slots=True)
class ConstructorAttempt:
 identifier:str
 frozen_role:str
 frozen_signature:str
 required_signature:str
 native_trace_matches:bool
 signature_adapter_exists:bool
 declaration_exists:bool
 admitted:bool
 rejection:str

@dataclass(frozen=True,slots=True)
class MissingConstructor:
 identifier:str
 role:str
 required_fields:tuple[str,...]
 verification_laws:tuple[str,...]
 source_type:str
 target_type:str
 supplied_now:bool
 reopening_value:str

@dataclass(frozen=True,slots=True)
class Work293Report:
 identifier:str
 source_pins:tuple[tuple[str,str],...]
 source_pins_ok:bool
 trace:FactorSyzygyTrace
 attempts:tuple[ConstructorAttempt,...]
 missing:MissingConstructor
 wrong_sign_residual:str
 wrong_sign_rejected:bool
 zero_fiber_reflects_global_proof:bool
 addressless_trace_admitted:bool
 factor_trace_proves_cycle:bool
 factor_trace_proves_koszul_nonboundary:bool
 etp_proof_cell_admitted:bool
 proof_meaning_manufactured:bool
 exact_reopening_data_published:bool
 controls:tuple[tuple[str,bool],...]
 conclusion:str
 digest:str

def build_work293_report()->Work293Report:
 x,y=sp.symbols("x y");f=(x**2,x*y);s=(-y,x)
 contributions=tuple(sp.expand(a*b) for a,b in zip(s,f));residual=sp.expand(sum(contributions))
 boundary=(-x*y,x**2)
 trace=_seal(FactorSyzygyTrace(
  "factor-trace/nonregular-primitive-syzygy/v1","Q[x,y]",tuple(map(str,f)),tuple(map(str,s)),
  ("constraint[0]/mul(x,x)","constraint[1]/mul(x,y)","coefficient[0]/neg(y)","coefficient[1]/x"),
  tuple(map(str,contributions)),"x^2*y",str(residual),
  "Koszul d2=(-xy,x^2)=x*(-y,x)",
  "(-y,x) is not divisible by x because -y is not in the ideal (x)",
  residual==0,boundary==(sp.expand(x*s[0]),sp.expand(x*s[1])),
  sp.rem(-y,x,x)!=0,True,False,""))
 required="polynomial syzygy: (R; f_i; a_i; addresses) with sum a_i f_i=0"
 attempts=(
  ConstructorAttempt("work224-correction-cell","rewrite:2","parallel dg-chain routes plus chain homotopy Q",required,False,False,False,False,"no parallel-route/Q boundary for constraint coefficients"),
  ConstructorAttempt("work236-factor-Q-cell","rewrite:2","factor-incidence correction transported along j=(1,1)",required,False,False,False,False,"factor-specific conormal inclusion does not accept a polynomial syzygy vector"),
  ConstructorAttempt("work262-taylor-cell","rewrite:3/4","four-generator Taylor subset boundary over Z[x0,x1,x2,x3]",required,False,False,False,False,"no typed specialization from the nonregular two-generator boundary"),
 )
 missing=MissingConstructor(
  "missing/polynomial-syzygy-proof-cell/v1","constraint-syzygy:2",
  ("coefficient ring","ordered boundary generators","coefficient vector","occurrence addresses","declaration identifier","child factor traces"),
  ("typed source and target coincide","signed polynomial residual is zero","addresses cover every occurrence","children and declaration verify","nonboundary claims require a separate divisibility witness"),
  "ordered polynomial constraint boundary","declared proof-relevant syzygy cell",False,
  "would admit this cycle trace without changing the frozen ETP rewrite:2/3/4 inventories")
 wrong=sp.expand((-y)*f[0]+(-x)*f[1])
 return _seal(Work293Report(
  WORK293_IDENTIFIER,SOURCE_PINS,all(_sha(p)==h for p,h in SOURCE_PINS),trace,attempts,missing,
  str(wrong),wrong!=0,False,False,trace.cycle_exact,
  trace.primitive_nondivisibility_exact,False,False,True,
  (("source-pins",all(_sha(p)==h for p,h in SOURCE_PINS)),
   ("factor-trace",trace.admitted_as_factor_trace and trace.cycle_exact),
   ("wrong-sign",wrong!=0),
   ("all-inventory-attempts-rejected",not any(a.admitted for a in attempts)),
   ("no-etp-cell",not trace.admitted_as_etp_cell),
   ("missing-constructor-exact",len(missing.required_fields)==6 and len(missing.verification_laws)==5)),
  "the nonregular obstruction has a native factor trace and a separate divisibility witness, but no frozen ETP constructor has its boundary signature", ""))

def verify_work293_report(r:Work293Report,*,freeze_digest:bool=True)->bool:
 return (r.identifier==WORK293_IDENTIFIER and r.source_pins_ok
  and r.trace.cycle_exact and r.trace.boundary_factor_exact and r.trace.primitive_nondivisibility_exact
  and r.trace.admitted_as_factor_trace and not r.trace.admitted_as_etp_cell
  and len(r.attempts)==3 and not any(a.admitted or a.signature_adapter_exists for a in r.attempts)
  and not r.missing.supplied_now and r.missing.role=="constraint-syzygy:2"
  and r.wrong_sign_rejected and r.wrong_sign_residual=="-2*x**2*y"
  and not r.zero_fiber_reflects_global_proof and not r.addressless_trace_admitted
  and r.factor_trace_proves_cycle and r.factor_trace_proves_koszul_nonboundary
  and not r.etp_proof_cell_admitted and not r.proof_meaning_manufactured
  and r.exact_reopening_data_published and all(ok for _,ok in r.controls)
  and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest:bool=True)->Work293Report:
 r=build_work293_report()
 if not verify_work293_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-293 ETP admission failed")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
