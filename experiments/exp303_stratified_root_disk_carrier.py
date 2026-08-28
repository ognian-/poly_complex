#!/usr/bin/env python3
"""Experiment 303: Work-288 stratified root disk carrier."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import stratified_root_disk_carrier as model  # noqa:E402
PARENT="13621dc";SOURCE="f68cfda1b849c2197df8d78916feaf205cc7f5b7213536f910e813995e0959a6"
SCOPE={"apoly/stratified_root_disk_carrier.py","experiments/exp303_stratified_root_disk_carrier.py","work-288.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check()
print("\nA. Filled source and base\n------------------------")
check("source",sha("apoly/stratified_root_disk_carrier.py")==SOURCE)
check("report",model.verify_work288_report(r))
check("source chain",r.source_chain_squared_zero and r.source_homology==(1,0,0))
check("base chain",r.base_homology==(1,0,0))
check("chain map",all(r.chain_map_checks))
print("\nB. Boundary and attachment\n-------------------------")
check("connected boundary",r.boundary_cover_homology==(1,1))
check("degree two",r.boundary_cycle_image==r.cellular_degree==2)
check("filling boundary",r.filling_boundary==(0,0,1,1))
check("cycle killed",r.boundary_cycle_killed)
check("omission control",r.branch_omission_retains_h1)
check("controls",all(ok for _,ok in r.controls))
print("\nC. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
