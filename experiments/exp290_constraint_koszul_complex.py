#!/usr/bin/env python3
"""Experiment 290: Work-275 constraint Koszul carrier."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import constraint_koszul_complex as work  # noqa: E402
SOURCE_HASH="8b7e58714f5c46e954ae5f787451b6e4ff76f111c74d231aecce6bf688968270"; PARENT="6adf89f"
SCOPE={"apoly/constraint_koszul_complex.py","experiments/exp290_constraint_koszul_complex.py","work-275.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check()
print("\nA. Native degree tower\n----------------------")
check("report",work.verify_work275_report(r)); check("source",hashlib.sha256((ROOT/"apoly/constraint_koszul_complex.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("ranks 1,3,3,1",tuple(x.rank for x in r.degree_objects)==(1,3,3,1))
check("native readings",tuple(x.native_reading for x in r.degree_objects)==("coordinate/solution algebra target","three constraint generators","three pair syzygies","one relation among pair syzygies"))
check("d1 d2 zero",r.d1d2_zero); check("d2 d3 zero",r.d2d3_zero)
check("generic ranks",r.fraction_field_ranks==(1,2,1)); check("generic acyclicity",r.fraction_field_homology_dimensions==(0,0,0,0))
check("regularity certificate",len(r.regular_sequence_certificate)==3)
print("\nB. Nonregular falsifier\n----------------------")
check("primitive cycle",r.nonregular_primitive_cycle==("z","-x") and r.nonregular_cycle_residual=="0")
check("not Koszul boundary",r.nonregular_not_koszul_boundary); check("H1 survives",r.nonregular_h1_survives)
check("d-square not exactness","does not imply exactness" in r.nonclaims[0])
print("\nC. Scope\n--------")
check("parent Work274",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
