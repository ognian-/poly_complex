#!/usr/bin/env python3
"""Experiment 288: Work-273 constraint Jacobian and conormal gate."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import constraint_jacobian_conormal as work  # noqa: E402

SOURCE_HASH = "63e4ba24f0c3aefc88b1c99defb93d51624a8606b143e817e2f2dc3ea1482d65"
PARENT = "e21ecaa"
SCOPE = {"apoly/constraint_jacobian_conormal.py",
         "experiments/exp288_constraint_jacobian_conormal.py", "work-273.md"}
passed = failed = 0
def check(label, condition, detail=""):
    global passed, failed
    if condition is True: passed += 1; print("  [PASS] " + label)
    else: failed += 1; print("  [FAIL] " + label + ": " + str(detail))
def git(*args):
    p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode == 0 else ""

r=work.self_check()
print("\nA. Tangent systems\n------------------")
check("report", work.verify_work273_report(r))
check("source", hashlib.sha256((ROOT/"apoly/constraint_jacobian_conormal.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("three panels", len(r.panels)==3)
check("points solve constraints", r.all_points_solve)
check("Jacobian kernels", r.all_tangents_solve_linearization)
check("dual coefficient equals Jv", r.dual_numbers_equal_jacobian)
check("tangent dimensions", (r.inverse_tangent_dimension,r.root_tangent_dimension,r.composite_tangent_dimension)==(1,1,2))
check("root implicit/EML slope", r.root_implicit_slope=="1/4" and "1/4" in r.root_eml_expected_slope)
check("composition chain rule", r.composite_chain_tangent==("du=-dx/4","dv=du+dz"))
print("\nB. Conormal boundary\n--------------------")
check("one df per equation", all(len(p.conormal_generators)==len(p.equations) for p in r.panels))
check("typed conormal map", r.conormal_map.startswith("I/I^2"))
check("three nonclaims", len(r.nonclaims)==3)
print("\nC. Scope\n--------")
check("parent Work272", subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope", changed==SCOPE, sorted(changed^SCOPE))
check("no failures", failed==0, failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
