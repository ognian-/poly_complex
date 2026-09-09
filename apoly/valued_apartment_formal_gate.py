#!/usr/bin/env python3
"""Work 2293: compile and audit the valued-apartment Lean spine."""
from __future__ import annotations

import argparse,json,os,re,subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2293-valued-apartment-formal-gate/v1"
ARCHIVE="evidence/Valued-apartment-formal-gate-v1.json"
MODULE="env-lean/EnvLean/ValuedApartmentRelativeFibre.lean"
REVIEW="evidence/Valued-apartment-independent-reconstruction-v1.json"


def build(write=False):
 text=(ROOT/MODULE).read_text();review=json.loads((ROOT/REVIEW).read_text())
 lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
 packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
 env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
 cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",MODULE)
 run=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True);output=run.stdout+run.stderr
 names=tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)",text,re.MULTILINE))
 checks={
  "review_passes":review["failures"]==0,
  "Lean_compiles_warning_free":run.returncode==0 and not output.strip(),
  "at_least_thirty_theorems":len(names)>=30,
  "no_sorry_admit_or_axiom":not re.search(r"\b(sorry|admit|axiom)\b",text),
  "transition_and_carry_formalized":all(n in names for n in ("transition_cocycle","carry3_cocycle","section_carry_reconstructs")),
  "metric_and_address_formalized":all(n in names for n in ("coefficient_address_reconstructs","euclidean_cross_term")),
  "bicomplex_formalized":all(n in names for n in ("incidence_cech_commute","total_defect_square_zero")),
  "torsion_boundary_formalized":all(n in names for n in ("rational_two_fills_one","integral_two_does_not_fill_one")),
  "precision_formalized":all(n in names for n in ("residue_tower_compatibility","angular_restriction_compatibility")),
  "scope_comment_excludes_global_claims":"remain outside" in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "module":MODULE,"theorem_names":names,"theorem_count":len(names),"compiler_output":output,
  "excluded":("global valuation topology","perfectoid realization","completed-solid hyperdescent","analytic EML"),
  "historical_work_replays":0,"authority":"warning-free Lean finite formal spine",
 },checks,write=write)


if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)

