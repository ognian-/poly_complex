#!/usr/bin/env python3
"""Experiment 294: Work-279 formal ODE jet constraints."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import formal_ode_jet_constraints as work  # noqa: E402
SOURCE_HASH="f800af09943ed2a6d3a0f67b38eb11a03c708bad25c674d5176277e1d0a3e9d3"; PARENT="a41e8be"
SCOPE={"apoly/formal_ode_jet_constraints.py","experiments/exp294_formal_ode_jet_constraints.py","work-279.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check()
print("\nA. Finite ODE systems\n---------------------")
check("report",work.verify_work279_report(r)); check("source",hashlib.sha256((ROOT/"apoly/formal_ode_jet_constraints.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("six compatible orders",len(r.orders)==6 and r.truncation_failures==0)
check("first jet",tuple(map(str,r.first_jet))==("3","3")); check("sixth jet",tuple(map(str,r.sixth_jet))==("3","3","3/2","1/2","1/8","1/40","1/240"))
check("triangular determinants",tuple(x.jacobian_determinant for x in r.orders)==(1,2,6,24,120,720))
check("initial data gives rigidity",r.all_rational_systems_unique and r.initial_data_removes_one_parameter)
check("derivative lowers order",r.derivative_lowers_order.startswith("D:J_N")); check("ordinary D not square zero","!= 0" in r.ordinary_d_squared_example)
print("\nB. Honest boundaries\n--------------------")
check("characteristic two obstruction",r.characteristic_two_consistent_through_order_one and r.characteristic_two_order_two_obstructed)
check("formal semantic object","inverse system" in r.semantic_object); check("no analytic existence",not r.analytic_existence_claimed)
check("three nonclaims",len(r.nonclaims)==3)
print("\nC. Scope\n--------")
check("parent Work278",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
