#!/usr/bin/env python3
"""Experiment 297: Work-282 lazy differential-constraint family."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import indexed_differential_constraint_family as work  # noqa: E402
SOURCE_HASH="95d77819acba34a80295b04ea1012102cd2df1d4fafa26424937eb1fb8f97120"; PARENT="0493933"
SCOPE={"apoly/indexed_differential_constraint_family.py","experiments/exp297_indexed_differential_constraint_family.py","work-282.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check(); N=10**12
print("\nA. Lazy family\n--------------")
check("report",work.verify_work282_report(r)); check("source",hashlib.sha256((ROOT/"apoly/indexed_differential_constraint_family.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("ambient trillion",r.ambient_size==N and r.full.fiber_count==N)
check("symbolic ranks",r.full.koszul_ranks==(N,4*N,6*N,4*N,N)); check("15 trillion cells",r.total_cell_count==15*N)
check("52 trillion Stokes checks represented",r.total_stokes_checks==52*N)
check("no materialization",not r.ambient_iteration_performed and all(not x.materialized for x in (r.full,r.left,r.right,r.union,r.intersection)))
print("\nB. Closed observations\n----------------------")
check("restriction",r.restriction_closed); check("union",r.union_closed and r.union.intervals==((2,10),))
check("intersection",r.intersection_closed and r.intersection.intervals==((5,7),)); check("reversal involution",r.reindex_closed and r.reverse_involutive)
check("local adapter and Stokes",r.local_adapter_squares==(True,True,True) and r.local_stokes_checks==52)
check("no cross-index incidence",not r.schema.cross_index_incidence and len(r.excluded_global_laws)==4)
print("\nC. Scope\n--------")
check("parent Work281",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
