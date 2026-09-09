#!/usr/bin/env python3
"""Work 2394: warning-free Lean gate for the stable campaign spine."""
from __future__ import annotations

import argparse,json,os,re,subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
MODULE="env-lean/EnvLean/RelativeStrategyDerivedEffectivity.lean"
ARCHIVE="evidence/Relative-strategy-derived-effectivity-formal-gate-v1.json"


def build(write=False):
 text=(ROOT/MODULE).read_text()
 theorem=json.loads((ROOT/"evidence/Finite-boundary-strategy-derived-effectivity-theorem-v1.json").read_text())
 lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
 packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
 env=dict(os.environ);env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
 cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",
      f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),
      "-DwarningAsError=true",MODULE)
 run=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True);output=run.stdout+run.stderr
 names=tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)",text,re.MULTILINE))
 required=("allowedPairs_contravariant","transportedPeriod_gaugeDelta","period_zero_has_potential",
           "twisted_stokes","nonflat_period_covariance","sign_transport_boundary",
           "cochain_d_squared","eml_coordinate_weights","nonlinear_response_split",
           "search_visibility_not_authority")
 checks={
  "aggregate_theorem_passes":theorem["failures"]==0,
  "Lean_compiles_warning_free":run.returncode==0 and not output.strip(),
  "at_least_twenty_five_theorems":len(names)>=25,
  "all_required_theorems":all(x in names for x in required),
  "no_sorry_admit_or_axiom":not re.search(r"\b(sorry|admit|axiom)\b",text),
  "relative_boundary_formalized":"allowedPairs_contravariant" in names,
  "period_classification_both_directions":all(x in names for x in ("transportedPeriod_gaugeDelta","period_zero_has_potential")),
  "fill_and_holonomy_formalized":all(x in names for x in ("twisted_stokes","nonflat_parity_invariant")),
  "local_handle_boundary_formalized":"sign_transport_boundary" in names,
  "object_degree_d_squared_formalized":"cochain_d_squared" in names,
  "scope_comment_excludes_global_claims":"remain outside" in text,
 }
 return emit_artifact("Coh_poly/work2394-relative-strategy-derived-effectivity-formal-gate/v1",ARCHIVE,
  {"work":2394,"module":MODULE,"theorem_names":names,"theorem_count":len(names),
   "compiler_output":output,
   "excluded":("combinatorial enumeration proof","general strong-Morse topology","general stack effectivity","derived completion beyond the bounded theorem","all-n cone fold"),
   "authority":"warning-free Lean stable algebraic spine"},checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
