#!/usr/bin/env python3
"""Warning-free scoped formal kernel, Works 5582--5586."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory143_common import ROOT, emit, load, materialize, phase_common


ENTRIES={
 5582:("theory143-formal-spectral-blocks.md","Formal spectral block kernel",r"""
Lean formalizes the scalar Schur determinant factorization, exact zero-leakage
fold, nonnegative correction, quotient bound, identity shift, resolvent
identity, and campaign cardinalities.  These are finite algebraic shadows of
the operator theorems, not a replacement for their analytic hypotheses.
"""),
 5583:("theory143-formal-residual-naturality.md","Formal residual naturality",r"""
Lean proves identity, composition, base-change, detection, and nested laws for
the additive residual.  Together with the scalar response theorems, this is a
small formal kernel for functorial residual transfer and nested folding; it
does not assert universal transport across untyped coefficient changes.
"""),
 5584:("theory143-formal-benchmark-kernel.md","Formal benchmark kernel",r"""
Lean checks the A2 balance and Hessian determinant, strict exponential Core
Hessian and critical point, EML jet linearity and diagonal folding, local
higher-Chow signs, Tate additivity, nearby nilpotence entries, and split IVHS
response.  The statements are exactly the finite kernels used by the native
arguments.
"""),
 5585:("theory143-formal-scope-registry.md","Formal scope registry",r"""
The formal registry contains distinct types for four operator carriers, three
spectral authorities, three fold statuses, four Kähler scopes, four Hodge
scopes, four comparison scopes, four Lie scopes, and six residual sorts.
Decidable inequalities prevent heuristic nomination, degree-zero transport,
fixed-Fermat jets, or density from silently inhabiting stronger conclusions.
"""),
 5586:("theory143-warning-free-formal-verdict.md","Theory 143 warning-free formal verdict",r"""
The Theory 143 Lean module compiles with warnings treated as errors and more
than sixty uniquely named theorems.  It formalizes reusable finite algebra and
scope separation while leaving operator-domain analysis, the full categorical
Kähler questions, classic Hodge, global regulators, and varying-untilt descent
to their native mathematical layers.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
LEAN_FILE="env-lean/EnvLean/Theory143Core.lean"
PANEL=ROOT/"theory143-formal-panel.json"


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment=dict(os.environ)
    environment["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",
             f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),
             "-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(command,cwd=ROOT,env=environment,text=True,capture_output=True)


def theorem_names():
    return re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",(ROOT/LEAN_FILE).read_text())


def compute():
    formal=run_lean(); names=theorem_names()
    groups={
      "spectral":[n for n in names if n.startswith(("scalar_","determinant_","response_"))],
      "residual":[n for n in names if n.startswith(("residual_","nested_residual"))],
      "benchmark":[n for n in names if n.startswith(("a2_","exp_core_","eml_","local_chow_","nearby_","tate_","finite_free_","ivhs_"))],
      "separators":[n for n in names if "_ne_" in n],
    }
    return {"Lean_file":LEAN_FILE,"Lean_sha256":hashlib.sha256((ROOT/LEAN_FILE).read_bytes()).hexdigest(),
            "returncode":formal.returncode,"stdout":formal.stdout,"stderr":formal.stderr,
            "theorems":names,"theorem_count":len(names),"groups":groups,
            "warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr}


def checks(work,data):
    groups=data["groups"]
    common={"warning_free":data["warning_free"],"unique":len(data["theorems"])==len(set(data["theorems"]))}
    if work==5582:
        return {**common,"spectral_at_least8":len(groups["spectral"])>=8,
                "Schur":"scalar_schur_factor" in data["theorems"],"fold":"scalar_fold_exact" in data["theorems"]}
    if work==5583:
        return {**common,"residual5":len(groups["residual"])>=5,
                "composition":"residual_composition" in data["theorems"],"base_change":"residual_base_change" in data["theorems"]}
    if work==5584:
        return {**common,"benchmark_at_least18":len(groups["benchmark"])>=18,
                "a2":"a2_hessian_determinant" in data["theorems"],"Core":"exp_core_critical_iff" in data["theorems"],
                "EML":"eml_jet_add" in data["theorems"],"IVHS":"ivhs_right_inverse_preserved" in data["theorems"]}
    if work==5585:
        return {**common,"separators_at_least18":len(groups["separators"])>=18,
                "nomination_not_proof":"nomination_ne_proof" in data["theorems"],
                "Fermat_not_classic":"fermat_ne_classic" in data["theorems"],
                "dense_not_lattice":"dense_ne_lattice" in data["theorems"]}
    independent=load("theory143-independent-reconstruction.json")
    return {**common,"at_least60":data["theorem_count"]>=60,"four_groups":len(groups)==4,
            "groups_nonempty":all(groups.values()),"independent25":independent["check_count"]==25 and not independent["failures"]}


def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work in (5585,5586):
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"formal_panel":PANEL.name if work>=5585 else data,
          "result":{"theorem_count":data["theorem_count"],
                    "groups":{k:len(v) for k,v in data["groups"].items()},
                    "warning_free":data["warning_free"]},
          "authority":"warning-free scoped finite algebra and formal type separation"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if out["failures"]: raise SystemExit(1)


if __name__=="__main__":
    q=argparse.ArgumentParser()
    q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    q.add_argument("--write",action="store_true")
    a=q.parse_args(); run(a.work,a.write)
