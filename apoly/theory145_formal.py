#!/usr/bin/env python3
"""Warning-free scoped formal kernel, Work 5896."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory145_common import ROOT, emit, materialize, phase_common


ENTRIES={
 5896:("theory145-warning-free-formal-kernel.md","Theory 145 warning-free formal kernel",r"""
The Theory 145 Lean module compiles with warnings treated as errors and
contains 64 uniquely named theorems.  It checks the finite Gersten and
Fourier arithmetic, coupled parity, integral Picard--Lefschetz braid and
symplectic laws, Newton reconstruction, multiplicative holonomy and gauge
covariance, harmonic-energy response, and six scope families.  Sturm theory,
analytic perturbation, Anosov geometry, and global conjectures remain under
their native mathematical arguments rather than being simulated formally.
"""),
}
SLUGS={5896:"Theory145-warning-free-formal-kernel"}
LEAN_FILE="env-lean/EnvLean/Theory145Core.lean"
PANEL=ROOT/"theory145-formal-panel.json"


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
    env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
         str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)


def theorem_names():
    return re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",(ROOT/LEAN_FILE).read_text())


def compute():
    run=run_lean();names=theorem_names();groups={
      "cycle_factor":[n for n in names if n.startswith(("Gersten_","relation_","coordinate_","Fourier_","packet_","quadratic_"))],
      "Kahler_root":[n for n in names if n.startswith(("coupl","even_","Na_","Nb_","PL_","Ta_","Tb_","root_"))],
      "spectral_untilt":[n for n in names if n.startswith(("newton","Galerkin_","circle_","hard_","cyclic_","untilt_","gauge_","holonomy_","Cech_","condensed_","Tate_"))],
      "Lie_response":[n for n in names if n.startswith(("harmonic_","density_","Anosov_"))],
      "scope":[n for n in names if n.endswith(("_global","_classic","_unmarked","_general","_analytic","_lattice","_classification","_native"))],
    }
    return {"Lean_file":LEAN_FILE,"Lean_sha256":hashlib.sha256((ROOT/LEAN_FILE).read_bytes()).hexdigest(),
            "returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,"theorems":names,
            "theorem_count":len(names),"groups":groups,
            "warning_free":run.returncode==0 and not run.stdout and not run.stderr,"historical_replays":0}


def checks(d):
    g=d["groups"]
    return {"warning_free":d["warning_free"],"exact64":d["theorem_count"]==64,"unique":len(d["theorems"])==len(set(d["theorems"])),
            "cycle12":len(g["cycle_factor"])>=12,"Kahler_root14":len(g["Kahler_root"])>=14,
            "spectral_untilt14":len(g["spectral_untilt"])>=14,"Lie6":len(g["Lie_response"])>=6,
            "scope8":len(g["scope"])>=8,"braid":"PL_braid" in d["theorems"],"gauge":"gauge_holonomy" in d["theorems"],
            "energy":"harmonic_energy_second_difference" in d["theorems"],"no_replay":d["historical_replays"]==0}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    d=compute()
    if write:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"formal_panel":PANEL.name,"result":{"theorem_count":d["theorem_count"],
          "groups":{k:len(v) for k,v in d["groups"].items()},"warning_free":d["warning_free"]},
          "authority":"warning-free finite formal shadow with native analytic authority and explicit scope separation"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(d)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=[5896],required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
