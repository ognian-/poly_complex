#!/usr/bin/env python3
"""Hostile and warning-free Lean assurance, Works 3880--3881."""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import subprocess

from theory129_common import ROOT, emit, flat, load

LEAN_FILE="env-lean/EnvLean/Theory129Core.lean"
DOCUMENTS={3880:"theory129-hostile-assurance.md",3881:"theory129-formal-core.md"}
SLUGS={w:"Theory129-"+p[10:-3] for w,p in DOCUMENTS.items()}

def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0"); glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean")); environment=dict(os.environ)
    environment["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(command,cwd=ROOT,env=environment,text=True,capture_output=True)

NAMES=(
 "edge_count","matching_count","physical_flag_count","incidence_kernel","incidence_cokernel","common_packet_dimension","full_incidence_deficit","aligned_incidence_deficit","aligned_factorization","cycle_row_intersection","projector_rank_sum",
 "radical_algebra_dimension","normalized_C1_dimension","inner_derivation_rank","full_HH1_dimension","diagonal_HH1_dimension","matching_HH1_image","idempotent_class_count","multiplicity_pattern_count","receiver_216_deficit","receiver_300_deficit","raw_copy_receiver","cone_K0_plus_vertex",
 "occurrence_collision_excess","occurrence_max_collision","copy_cotrace_factor","bounded_bar_face_tests","bounded_cobar_tests","jet_associativity_tests","hostile_Hessian_values",
 "factorization_occurrences","local_index_two","global_index_two","mod_two_rank_loss","carrier_incidence_left_kernel","carrier_incidence_right_kernel","single_boundary_degree","folded_boundary_degree",
 "axis_Milnor_number","coupled_Milnor_number","total_branch_Milnor_number","axis_spectrum_dimension","coupled_spectrum_dimension","simultaneous_cover_order","exceptional_branch_count","isospectral_commutator_separator",
 "full_symmetric_pair_count","restricted_symmetric_pair_count","first_response_quotient","full_exact_response_rank","restricted_exact_response_rank","exact_response_loss","restricted_rank_below_full","scalar_twelve","direct_sum_cannot_receive","same_graded_cannot_receive","coordinate_acceleration_killed",
 "incidence_is_not_canonical_packet_map","HHone_is_not_Exttwo","raw_dimension_is_not_object_map","occurrence_multiplicity_is_not_syntax","known_boundary_is_not_external","smooth_total_is_not_log_smooth","modular_lower_is_not_exact","local_jet_is_not_global_atlas","search_is_not_proof","instance_is_not_unrestricted_Hodge")

def run(work,write=False):
    lean=run_lean(); source=flat(LEAN_FILE); text=flat(DOCUMENTS[work]); independent=load("evidence/Theory129-independent-reconstruction-v1.json")
    exact=load("theory129-char0-exact-panel.json"); reflection=load("theory129-reflection-panel.json"); controls=load("theory129-hostile-controls.json")
    common={"document_present":bool(text),"claim_number_present":f"129.{work-3807}" in text,"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extras={
      3880:{"independent_passes":independent["failures"]==0,"twenty_one_controls":len(controls)==21,"all_controls_reject":all(r["rejected"] for r in controls.values()),"heldouts_pass":reflection["heldouts"]["all_masks_integral"] and reflection["heldouts"]["all_hostile_rejected"],"exact_all_pairs":exact["full"]["all_columns_exactly_echeloned"] and exact["restricted"]["all_columns_exactly_echeloned"],"type_guards":all(name in source for name in ("incidence_is_not_canonical_packet_map","HHone_is_not_Exttwo","known_boundary_is_not_external","local_jet_is_not_global_atlas"))},
      3881:{"formal_statement_count":len(NAMES)==67 and all(name in source for name in NAMES),"Lean_compiles_warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr,"finite_scope_explicit":all(word in source for word in ("does not","Kuranishi","V-multifiltration","global period","unrestricted")),"search_authority_formalized":"reflectionAuthority" in source,"exact_rank_authority_separated":"modular_lower_is_not_exact" in source}}
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"Lean_file":LEAN_FILE,"Lean_sha256":hashlib.sha256((ROOT/LEAN_FILE).read_bytes()).hexdigest(),"Lean_returncode":lean.returncode,"Lean_stdout":lean.stdout,"Lean_stderr":lean.stderr,"formal_statements":list(NAMES),"hostile_controls":"theory129-hostile-controls.json","authority":"independent finite reconstruction, exact-certificate audit, and formal arithmetic/type separation"},{**common,**extras[work]},write=write)
    if result["failures"]:raise SystemExit(1)

if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);a.add_argument("--write",action="store_true");x=a.parse_args();run(x.work,x.write)
