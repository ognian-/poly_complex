#!/usr/bin/env python3
"""Finite KMS and virtual arithmetic phase, Works 9593--9608."""
from __future__ import annotations
import argparse,json
from theory166_common import ROOT,emit,materialize,phase_common,serial
from theory166_kms import full_panel


ROWS=[
 ("finite-matrix-algebra","Finite arithmetic matrix algebra","The basis indexed by one through twelve gives a full finite matrix algebra with diagonal formal Hamiltonian log n."),
 ("finite-Gibbs-state","Exact finite Gibbs state","For positive integral beta the normalized diagonal weights n to minus beta define an exact rational state."),
 ("matrix-unit-KMS","Matrix-unit KMS theorem","All matrix-unit quadruples satisfy phi of AB equals phi of B sigma at i beta of A for beta one, two, and three."),
 ("truncated-shift-partial-isometry","Truncated multiplication partial isometry","Multiplication by m acts on every in-range basis index and retains its cutoff defect rather than pretending to be an isometry."),
 ("shift-KMS","Shift-adjoint KMS identity","The truncated shift and its adjoint satisfy the exact finite KMS identity with the analytic factor m to minus beta."),
 ("shift-time-covariance","Formal shift-energy covariance","The diagonal Hamiltonian obeys the exact formal commutator H U_m minus U_m H equals log m times U_m on the active domain."),
 ("cyclotomic-phase-covariance","Cyclotomic phase covariance","Residue phases obey D_r U_m equals U_m D_mr by modular multiplication without factoring the basis index."),
 ("virtual-binary-carrier","Virtual binary arithmetic carrier","A positive basis label is stored in binary with no materialized cutoff or list of preceding states."),
 ("virtual-semigroup","Virtual multiplication semigroup","Successive lazy shifts by a and b equal one shift by ab exactly for arbitrarily large represented indices."),
 ("virtual-formal-energy","Virtual formal energy","The energy law is carried by the multiplicative logarithm relation and does not require prime factorization of n."),
 ("virtual-bit-cost","Virtual bit-cost certificate","Grade-school multiplication, modular phase, and binary storage have polynomial upper bounds in operand bit lengths; this is a representation result, not a factoring result."),
 ("factor-observer-separation","Factor-observer separation theorem","Shift, phase, and formal energy make zero factor queries, while Mobius and factor-complex receivers attach as optional factor-dependent sidecars."),
 ("Mobius-sidecar","Finite Mobius observer sidecar","A finite factor-aware observer computes Mobius values with one factor query per index and remains detached from the virtual dynamics core."),
 ("thermodynamic-firewall","Finite-to-thermodynamic firewall","A finite Gibbs KMS state supplies neither an infinite-volume limit, a phase transition, nor a Bost--Connes C-star completion."),
 ("prime-algorithmic-firewall","Prime and algorithmic firewall","Succinct shifts do not compute Mobius without factors, prove cancellation or prime asymptotics, or yield polynomial-time integer factorization."),
 ("finite-KMS-synthesis","Theory 166 finite-KMS synthesis","Exact finite KMS dynamics and a lazy factor-independent semigroup-phase core coexist with an explicitly optional factor observer and sharp analytic scope guards."),
]
ENTRIES={9593+i:(f"theory166-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9593+i:f"Theory166-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory166-finite-KMS-panel.json"


def checks(work,p):
 kms=p["finite_KMS"];virtual=p["virtual_core"]
 return {**phase_common(work,ENTRIES[work][0]),
  "matrix_unit_KMS":kms["matrix_units"]["all_exact"],
  "matrix_checks_large":kms["matrix_units"]["checks"]>=60000,
  "shift_KMS":kms["shifts"]["all_exact"],
  "finite_shift_not_isometry":not kms["shifts"]["finite_shift_isometry"],
  "virtual_semigroup":virtual["semigroup_exact"],
  "phase_covariance":virtual["phase_covariance"],
  "zero_core_factor_queries":virtual["factor_queries_in_core"]==0,
  "factor_sidecar_positive":p["factor_observer"]["factor_queries"]>0,
  "sidecar_detached":not p["factor_observer"]["attached_to_core"],
  "succinct_schema":virtual["claims"]["succinct_schema"],
  "no_factoring_claim":not virtual["claims"]["integer_factorization"],
  "no_thermodynamic_limit":not p["scope_guards"]["thermodynamic_limit"],
  "no_prime_asymptotics":not p["scope_guards"]["prime_asymptotics"],
  "zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else full_panel()
 if write and not PANEL.exists():PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9500,"document":ENTRIES[work][0],"panel":p,
  "source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 a=argparse.ArgumentParser();a.add_argument("work",type=int,choices=sorted(ENTRIES));a.add_argument("--write",action="store_true");x=a.parse_args();print(json.dumps(serial(run(x.work,x.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
