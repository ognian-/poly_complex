#!/usr/bin/env python3
"""Experiment 293: Work-278 discrete Stokes and FTC."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import discrete_stokes_ftc as work  # noqa: E402
SOURCE_HASH="e59770ed7f1475d6d9f6a938d5ce401fca7b97d39b1834641d68bbd774dedeed"; PARENT="6bf43ff"
SCOPE={"apoly/discrete_stokes_ftc.py","experiments/exp293_discrete_stokes_ftc.py","work-278.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check()
print("\nA. Stokes and FTC\n-----------------")
check("report",work.verify_work278_report(r)); check("source",hashlib.sha256((ROOT/"apoly/discrete_stokes_ftc.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("52 basis Stokes checks",r.stokes_checks==52 and r.stokes_failures==0)
check("interval FTC",r.interval_integral_df==r.interval_boundary_value==8 and r.interval_ftc_exact)
check("subdivision",r.subdivided_edge_integrals==(4,4) and r.subdivision_exact and r.internal_midpoint_cancels)
check("triangle Stokes",r.triangle_stokes_exact); check("tetrahedron Stokes",r.tetra_stokes_exact)
check("orientation reversal",r.orientation_reversal_exact); check("integration by parts",r.integration_by_parts_exact)
print("\nB. Cross-lane duality and limits\n--------------------------------")
check("Koszul/cellular dual squares",r.koszul_dual_stokes_squares==(True,True,True))
check("nonexact form",r.nonexact_one_form_curl==1 and not r.nonexact_has_potential)
check("constant ambiguity",r.constant_ambiguity); check("no indefinite integration","indefinite" in r.nonclaims[2])
print("\nC. Scope\n--------")
check("parent Work277",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
