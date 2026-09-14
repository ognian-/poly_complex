#!/usr/bin/env python3
"""Warning-free scoped formal kernel, Works 5732--5736."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory144_common import ROOT, emit, load, materialize, phase_common


ENTRIES={
 5732:("theory144-formal-prism-totalizer.md","Formal prism and totalizer kernel",r"""
Lean verifies campaign cardinalities, sextic and cap invariants, the
rank-(520) nearby count, square-zero node action, logarithmic branch action,
its additive composition, naturality, and affine-reflection realization.
These are finite algebraic kernels of the response prism.
"""),
 5733:("theory144-formal-Kahler-response.md","Formal Kähler response kernel",r"""
Lean proves the abstract separable-absorption lemma, positivity of its
coefficient margin, transitivity of angular domination, dissipative
addition, and the source phase-triangle identity.  The native analytic
proofs of the exponential and trigonometric hypotheses remain authoritative.
"""),
 5734:("theory144-formal-Lie-residual.md","Formal Lie and residual kernel",r"""
Lean checks Weil cohomology dimensions, Schottky rational contraction
bounds, affine nilpotence, Newton moment identities and responses, tropical
weights, finite-free ranks, and Tate-coordinate covariance.  It formalizes
the exact small algebra, not projective-Anosov or Zariski-density analysis.
"""),
 5735:("theory144-formal-scope-registry.md","Formal Theory 144 scope registry",r"""
Distinct inductive types separate ambient, selected-cycle, global-cycle, and
classic-Hodge scopes; minimal, block, coupled, and global Kähler scopes;
finite, fixed-valued, varying-untilt, and unbounded completions; Lie tangent,
Anosov, dense, lattice, and classification scopes; four residual coordinates;
and three search authorities.
"""),
 5736:("theory144-warning-free-formal-verdict.md","Theory 144 warning-free formal verdict",r"""
The Theory 144 Lean module compiles with warnings treated as errors and at
least sixty uniquely named theorems.  Its finite kernels and type separators
support native reasoning without claiming analytic convergence, global
cycles, classic Hodge, full Kähler, varying-untilt descent, or Lie
classification.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
LEAN_FILE="env-lean/EnvLean/Theory144Core.lean"
PANEL=ROOT/"theory144-formal-panel.json"


def run_lean():
 lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
 packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
 env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
 cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
 return subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)


def theorem_names():return re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",(ROOT/LEAN_FILE).read_text())


def compute():
 formal=run_lean();names=theorem_names();groups={
  "prism":[n for n in names if n.startswith(("campaign_","sextic_","cap_","nearby_","prism_","branchP_","affine_"))],
  "Kahler":[n for n in names if n.startswith(("separable_","coefficient_","angular_","dissipative_","source_"))],
  "Lie_residual":[n for n in names if n.startswith(("Weil_","Schottky_","adjoint_","Lie_","newton","square_","cube_","trace_","tropical_","finite_","Tate_"))],
  "separators":[n for n in names if "_ne_" in n],
 }
 return {"Lean_file":LEAN_FILE,"Lean_sha256":hashlib.sha256((ROOT/LEAN_FILE).read_bytes()).hexdigest(),"returncode":formal.returncode,
         "stdout":formal.stdout,"stderr":formal.stderr,"theorems":names,"theorem_count":len(names),"groups":groups,
         "warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr}


def checks(work,d):
 g=d["groups"];base={"warning_free":d["warning_free"],"unique":len(d["theorems"])==len(set(d["theorems"]))}
 if work==5732:return {**base,"prism20":len(g["prism"])>=20,"branch":"branchP_add" in d["theorems"],"affine":"affine_reflection_product" in d["theorems"],"b3":"sextic_b3" in d["theorems"]}
 if work==5733:return {**base,"Kahler5":len(g["Kahler"])>=5,"absorption":"separable_absorption" in d["theorems"],"margin":"coefficient_margin_positive" in d["theorems"]}
 if work==5734:return {**base,"Lie20":len(g["Lie_residual"])>=20,"Newton":"newtonTwo_identity" in d["theorems"],"cone":"Schottky_contraction" in d["theorems"],"Tate":"Tate_coordinate_covariance" in d["theorems"]}
 if work==5735:return {**base,"separators12":len(g["separators"])>=12,"Hodge":"ambient_ne_classic" in d["theorems"],"Lie":"denseBase_ne_lattice" in d["theorems"],"search":"search_ne_native" in d["theorems"]}
 independent=load("theory144-independent-reconstruction.json")
 return {**base,"at_least60":d["theorem_count"]>=60,"four_groups":len(g)==4,"groups_nonempty":all(g.values()),"independent34":independent["check_count"]==34 and not independent["failures"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work in (5735,5736):PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"formal_panel":PANEL.name if work>=5735 else d,
       "result":{"theorem_count":d["theorem_count"],"groups":{k:len(v) for k,v in d["groups"].items()},"warning_free":d["warning_free"]},
       "authority":"warning-free finite formal shadow with explicit scope separation"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
