#!/usr/bin/env python3
"""Experiment 307: Work-292 branch AD and fold sensitivity."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import branch_ad_fold_sensitivity as model  # noqa:E402
PARENT="eda3929";SOURCE="c25268749dcef481337362bc3e111c7a1974d5246670c3a0c803c6fadd7bbcc7"
SCOPE={"apoly/branch_ad_fold_sensitivity.py","experiments/exp307_branch_ad_fold_sensitivity.py","work-292.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check()
print("\nA. Forward/reverse branch chart\n------------------------------")
check("source",sha("apoly/branch_ad_fold_sensitivity.py")==SOURCE)
check("report",model.verify_work292_report(r))
check("EML root derivative",r.eml_derivative_identity)
check("forward inverse",all(x.composed_forward==1 for x in r.rows))
check("reverse inverse",all(x.composed_reverse==1 for x in r.rows))
check("transpose pairings",all(x.transpose_pairing_exact for x in r.rows))
check("branch obstruction",r.branch_relative_homology==(1,1) and not r.branch_inverse_ad_defined)
print("\nB. Three information channels\n----------------------------")
check("conditioning grows",r.sensitivity_strictly_increases)
check("homology stays acyclic",r.punctured_homology_constant)
check("fold sums occurrences",r.occurrence_fold_explains_derivative_sum)
check("zero retains IDs",r.occurrence_provenance_survives_zero)
check("homology not conditioning",not r.cotangent_homology_explains_condition_number)
check("fold not monodromy",not r.occurrence_fold_explains_monodromy)
check("topology not conditioning",not r.topology_explains_condition_number)
check("controls",all(ok for _,ok in r.controls))
print("\nC. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
