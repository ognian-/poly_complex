#!/usr/bin/env python3
"""Experiment 289: Work-274 singularity and domain controls."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import constraint_singularity_controls as work  # noqa: E402
SOURCE_HASH="6532b1472c92f2c1c696eea53947e0792c59b0db15c2dfe3a7723b31c703aa71"; PARENT="c454888"
SCOPE={"apoly/constraint_singularity_controls.py","experiments/exp289_constraint_singularity_controls.py","work-274.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check()
print("\nA. Geometric distinctions\n-------------------------")
check("report",work.verify_work274_report(r)); check("source",hashlib.sha256((ROOT/"apoly/constraint_singularity_controls.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("four locus panels",len(r.panels)==4); check("root origin smooth",r.root_origin_full_smooth)
check("root projection ramified",r.root_origin_projection_ramified); check("cusp genuinely singular",r.cusp_origin_singular and r.cusp_tangent_dimension==2)
check("F5 branch fibers",r.root_fibers_f5[0]==(0,(0,)) and max(map(lambda q:len(q[1]),r.root_fibers_f5))==2)
print("\nB. Algebraic controls\n---------------------")
check("primitive nonregular syzygy",r.primitive_syzygy==("y","-x") and r.syzygy_residual=="0")
check("not generated without dividing x","x*(y,-x)" in r.koszul_multiple_relation)
check("characteristic two warning",r.characteristic_two_vertical_derivative=="0")
check("domain loss preserved","whole affine line" in r.domain_loss_control)
check("three nonclaims",len(r.nonclaims)==3)
print("\nC. Scope\n--------")
check("parent Work273",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
