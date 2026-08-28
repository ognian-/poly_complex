#!/usr/bin/env python3
"""Experiment 301: Work-286 relative cotangent and ramification."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import relative_cotangent_ramification as model  # noqa:E402
PARENT="c8d7907"; SOURCE="faf66a56a7b22394960989416ebefcafe3325f4c86aab5c5660dd69347c558cc"
SCOPE={"apoly/relative_cotangent_ramification.py","experiments/exp301_relative_cotangent_ramification.py","work-286.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def sha(path): return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check(); f={x.identifier:x for x in r.fibers}
print("\nA. Relative fibers\n------------------")
check("source",sha("apoly/relative_cotangent_ramification.py")==SOURCE)
check("report",model.verify_work286_report(r) and r.digest==model.EXPECTED_REPORT_DIGEST)
check("root away acyclic",r.root_away_acyclic and f["root-t1-char0"].relative_scalar==2)
check("branch H1/H0",r.root_branch_homology==(1,1))
check("characteristic two",f["root-t1-char2"].relative_scalar==0 and r.characteristic_two_everywhere_ramified)
check("inverse localization",r.inverse_localization_acyclic)
print("\nB. Distinctions\n---------------")
check("root total smooth",r.root_total_smooth_at_branch and f["root-t0-char0"].absolute_rank==1)
check("root projection ramified",f["root-t0-char0"].projection_ramified)
check("cusp total singular",r.cusp_total_singular_at_origin)
check("coefficient-sensitive",r.rank_is_coefficient_sensitive)
check("conditioning deferred",r.conditioning_not_inferred)
check("controls",all(ok for _,ok in r.controls))
print("\nC. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
