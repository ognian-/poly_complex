#!/usr/bin/env python3
"""Experiment 302: Work-287 nonregular resolution gap."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import nonregular_conormal_resolution_gap as model  # noqa:E402
PARENT="12237df";SOURCE="08d9a367c9c35b87d50548cdd44a02aef9d015c9311bb51e6954921ac92bb9c4"
SCOPE={"apoly/nonregular_conormal_resolution_gap.py","experiments/exp302_nonregular_conormal_resolution_gap.py","work-287.md"}
P=F=0
def check(label,c,detail=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+label)
 else:F+=1;print("  [FAIL] "+label+": "+str(detail))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check()
print("\nA. Three nonidentical objects\n----------------------------")
check("source",sha("apoly/nonregular_conormal_resolution_gap.py")==SOURCE)
check("report",model.verify_work287_report(r))
check("conormal origin",r.conormal_origin_homology==(2,2))
check("Koszul primitive cycle",r.primitive_cycle==("-y","x") and r.primitive_cycle_residual=="0")
check("Koszul H1",r.koszul_h1_module.startswith("H1"))
check("regular control",r.regular_control_h1_zero)
check("ideal module resolution",r.ideal_resolution_exact)
print("\nB. Precise reopening datum\n-------------------------")
check("three-term composite",r.base_changed_composite_zero)
check("next kernel",r.surviving_degree_three_kernel==("x","y"))
check("does not close",not r.full_cotangent_claim_admitted)
check("missing constructor","cofibrant" in r.missing_constructor)
check("controls",all(ok for _,ok in r.controls))
print("\nC. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
