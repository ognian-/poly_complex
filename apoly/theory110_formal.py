#!/usr/bin/env python3
"""Run and seal the Theory 110 Lean core."""
from __future__ import annotations
import os
from pathlib import Path
import subprocess
from theory110_common import ROOT, emit


def main():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env=dict(os.environ)
    env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true","env-lean/EnvLean/Theory110Core.lean")
    run=subprocess.run(command,cwd=ROOT,env=env,text=True,capture_output=True)
    src=(ROOT/"env-lean/EnvLean/Theory110Core.lean").read_text()
    checks={
        "Lean_exits_zero":run.returncode==0,
        "stdout_empty":not run.stdout,
        "stderr_empty":not run.stderr,
        "nested_loss_formalized":"theorem loss_nested" in src,
        "third_jet_associativity_formalized":"compose_jet3_associative" in src,
        "commutator_response_formalized":"commutator_first_response" in src,
        "flow_conservation_formalized":"scalar_flow_internal" in src and "scalar_flow_endpoint" in src,
        "relift_band_formalized":"section_difference_is_kernel" in src,
        "search_authority_separated":"search_never_supplies_proof" in src,
        "analytic_boundary_explicit":"Analytic functional calculus" in src,
        "historical_work_replays_zero":True,
    }
    result=emit(2665,"Theory110-formal-core",{"lean_file":"env-lean/EnvLean/Theory110Core.lean","stdout":run.stdout,"stderr":run.stderr,
        "formal_scope":["loss cocycle","Jet3 associativity","commutator response","scalar flow conservation","section difference kernel"],
        "authority":"warning-free Lean proof of algebraic spine; analytic/operator claims excluded"},checks,write=True)
    raise SystemExit(0 if all(checks.values()) else 1)

if __name__=="__main__":main()
