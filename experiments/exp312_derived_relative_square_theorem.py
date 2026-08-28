#!/usr/bin/env python3
"""Experiment 312: Work-297 relative square-map theorem."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import derived_relative_square_theorem as model  # noqa:E402
PARENT="416d603";SOURCE="b5f5e29342b7d0e97cfb8ef55643d546a4432e375853272bcdff84f0e95b1673"
SCOPE={"apoly/derived_relative_square_theorem.py","experiments/exp312_derived_relative_square_theorem.py","work-297.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check();t=r.theorem
print("\nA. Promoted local-to-global theorem\n---------------------------------")
check("source",sha("apoly/derived_relative_square_theorem.py")==SOURCE)
check("report",model.verify_work297_report(r))
check("tournament",r.selected_score==50 and r.promotion_admitted)
for step in t.proof_steps:check(step.identifier,step.verified)
print("\nB. Central consequences\n----------------------")
check("cotangent fibers",t.punctured_relative_homology==(0,0) and t.branch_fiber_homology==(1,1))
check("smooth ramification",t.total_space_smooth_at_branch and t.projection_ramified_at_branch)
check("degree/period",t.de_rham_degree==t.cellular_degree==2 and t.period_naturality)
check("monodromy matrix",t.boundary_equals_monodromy_minus_identity)
check("branch filling",t.filled_source_homology==(1,0,0))
check("trillion law",t.trillion_twisted_rank==2*10**12-1 and t.trillion_twisted_homology==(1,1))
check("local/global separation",t.etale_but_globally_nontrivial and not t.relative_acyclicity_reflects_monodromy)
print("\nC. Attacks and boundaries\n------------------------")
for attack in r.attacks:check(attack.identifier,attack.rejected)
check("char hypothesis",not t.characteristic_two_in_scope)
check("reopening paths",len(r.retained_reopening_paths)==4)
print("\nD. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
