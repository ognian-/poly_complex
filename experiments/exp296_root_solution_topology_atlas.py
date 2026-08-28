#!/usr/bin/env python3
"""Experiment 296: Work-281 root solution topology atlas."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import root_solution_topology_atlas as work  # noqa: E402
SOURCE_HASH="af53988f4f73b44795e6276800647550b52e9419c447e300864e9a9c67a26482"; PARENT="6bb08ee"
SCOPE={"apoly/root_solution_topology_atlas.py","experiments/exp296_root_solution_topology_atlas.py","work-281.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check(); c=r.connected_cover; t=r.trivial_cover
print("\nA. Solution-space topology\n--------------------------")
check("report",work.verify_work281_report(r)); check("source",hashlib.sha256((ROOT/"apoly/root_solution_topology_atlas.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("same point fiber",r.same_pointwise_fiber and r.point_fiber==(-1,1))
check("connected homology",(c.h0_rank,c.h1_rank)==(1,1)); check("trivial homology",(t.h0_rank,t.h1_rank)==(2,2))
check("different monodromy",r.different_monodromy); check("one edge opens, two close",c.one_edge_boundary==(-1,1) and c.two_edge_cycle_boundary==(0,0))
check("forgetful chain maps",c.chain_map_exact and t.chain_map_exact)
check("scalar not reflective",not r.scalar_evaluation_reflects_topology)
print("\nB. Cross-carrier readings\n-------------------------")
check("EML continuation switches",r.eml_branch_switch_exact and r.eml_continuation_multiplier=="exp(pi*i)=-1")
check("discriminant and vertical derivative",r.discriminant_at_branch==0 and r.branch_vertical_derivative==0)
check("six typed readings",len(r.readings)==6); check("history forgetting nonreflective",not r.history_forgetting_reflective)
check("no global principal section","not a global section" in r.nonclaims[2])
print("\nC. Scope\n--------")
check("parent Work280",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
