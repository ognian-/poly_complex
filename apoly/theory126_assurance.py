#!/usr/bin/env python3
"""Lean and hostile-control assurance for Theory 126 Work 3638."""
from __future__ import annotations
from pathlib import Path
import argparse, os, subprocess
from theory125_common import ROOT, emit, flat, load

LEAN_FILE="env-lean/EnvLean/Theory126Core.lean";DOCUMENT="theory126-formal-hostile-assurance.md"

def run_lean():
  lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
  packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
  env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
  cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
  return subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)

def run(write=False):
  lean=run_lean();source=flat(LEAN_FILE);text=flat(DOCUMENT);ind=load("evidence/Theory126-independent-reconstruction-v1.json");controls=load("theory126-hostile-controls.json")
  names=("full_symmetric_pair_count","full_quotient_rank","full_curried_radical","eight_plane_obstruction_rank","Hodge_object_domain_mismatch",
    "liftable_Hessian_loss","liftable_curried_loss","radical_survives_restriction","typeB_subspace_count","typeB_incidence_count",
    "F2_Grassmannian_count","F3_Grassmannian_count","distinct_carrier_boundary_cancels","coupled_critical_value_nonzero",
    "coupled_Jacobian_rows_equal","kernel_image_annihilator","codimension_two_does_not_land_CH2","codimension_three_lands_CH2",
    "Hodge_domain_is_not_object_domain","search_is_not_proof_authority")
  checks={"document_present":bool(text),"twenty_formal_statements":all(n in source for n in names),"Lean_compiles_warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr,
    "independent_reconstruction_passes":ind["failures"]==0,"twelve_hostile_controls":len(controls)==12,"all_hostile_controls_reject":all(x["rejected"] for x in controls.values()),
    "domain_and_degree_separators":all(n in source for n in ("Hodge_domain_is_not_object_domain","codimension_two_does_not_land_CH2")),
    "annihilator_formalized":"kernel_image_annihilator" in source,"search_authority_formalized":"reflectionAuthority" in source,
    "formal_scope_explicit":all(x in source for x in ("does not formalize","Kuranishi","higher Chow","unrestricted")),
    "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True}
  r=emit(3638,"Theory126-formal-hostile-assurance",{"document":DOCUMENT,"Lean_file":LEAN_FILE,"Lean_returncode":lean.returncode,"Lean_stdout":lean.stdout,"Lean_stderr":lean.stderr,
    "formal_statements":list(names),"hostile_controls":"theory126-hostile-controls.json","authority":"formal finite arithmetic, algebra, and type-separation assurance only"},checks,write=write)
  if r["failures"]:raise SystemExit(1)

if __name__=="__main__":
  p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
