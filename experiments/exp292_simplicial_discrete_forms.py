#!/usr/bin/env python3
"""Experiment 292: Work-277 simplicial discrete forms."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import simplicial_discrete_forms as work  # noqa: E402
SOURCE_HASH="d9d43cb61c9151240f603010253dd63ddb46a78de85557d48071e0dc076a05b5"; PARENT="c55f98e"
SCOPE={"apoly/simplicial_discrete_forms.py","experiments/exp292_simplicial_discrete_forms.py","work-277.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check()
print("\nA. Cochain DGA\n--------------")
check("report",work.verify_work277_report(r)); check("source",hashlib.sha256((ROOT/"apoly/simplicial_discrete_forms.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("cochain ranks",r.cochain_ranks==(4,6,4,1)); check("delta squared",r.d_squared_checks==14 and r.d_squared_failures==0)
check("graded Leibniz",r.leibniz_checks>0 and r.leibniz_failures==0); check("associativity",r.associativity_checks>0 and r.associativity_failures==0)
check("unit",r.unit_checks==30 and r.unit_failures==0); check("dense form control",r.dense_leibniz_exact)
print("\nB. Honest boundary\n------------------")
check("strict graded commutativity fails",r.strict_graded_commutativity_refuted)
check("forms assigned by cell dimension",r.object_per_dimension==((0,"discrete functions"),(1,"edge 1-forms"),(2,"face 2-forms"),(3,"volume 3-forms")))
check("no Hodge/antiderivative","antiderivative" in r.nonclaims[2])
print("\nC. Scope\n--------")
check("parent Work276",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
