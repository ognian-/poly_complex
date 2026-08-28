#!/usr/bin/env python3
"""Experiment 291: Work-276 constraint/cellular QHK adapter."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import constraint_cellular_qhk_adapter as work  # noqa: E402
SOURCE_HASH="058a5faa2f264541d3039f4e91679625a109e389dfbd3f89ca307a3f2201adbd"; PARENT="333a580"
SCOPE={"apoly/constraint_cellular_qhk_adapter.py","experiments/exp291_constraint_cellular_qhk_adapter.py","work-276.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check()
print("\nA. Typed specialization\n-----------------------")
check("report",work.verify_work276_report(r)); check("source",hashlib.sha256((ROOT/"apoly/constraint_cellular_qhk_adapter.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("four coefficients become one",r.evaluated_coefficients==(1,1,1,1))
check("degree shift ranks",tuple((a.koszul_degree,a.cellular_dimension,a.source_rank) for a in r.adapters)==((1,0,4),(2,1,6),(3,2,4),(4,3,1)))
check("edge boundary square",r.specialized_d2==r.cellular_d1)
check("face boundary square",r.specialized_d3==r.cellular_d2)
check("volume boundary square",r.specialized_d4==r.cellular_d3)
check("all squares",r.all_boundary_squares_commute)
print("\nB. Reflection controls\n---------------------")
check("nonzero witness killed",r.nonreflection_maps_to_zero)
check("solution point not adapter point",r.solution_specialization_is_zero_not_cellular)
check("semantics not reflected",not r.semantics_reflected)
check("three nonclaims",len(r.nonclaims)==3)
print("\nC. Scope\n--------")
check("parent Work275",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
