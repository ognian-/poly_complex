#!/usr/bin/env python3
"""Experiment 304: Work-289 constructible root local-system data."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import constructible_root_local_system as model  # noqa:E402
PARENT="fb650a0";SOURCE="c7d3db3ef16014487482884bc962a62cc73dc78ee13ba8d870af28cb49711645"
SCOPE={"apoly/constructible_root_local_system.py","experiments/exp304_constructible_root_local_system.py","work-289.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check()
print("\nA. Nearby and branch data\n------------------------")
check("source",sha("apoly/constructible_root_local_system.py")==SOURCE)
check("report",model.verify_work289_report(r))
check("swap H0/H1",(r.swap.h0_q,r.swap.h1_q)==(1,1))
check("invariants/coinvariants",(r.invariant_dimension_q,r.coinvariant_dimension_q)==(1,1))
check("specialization",r.monodromy_eta_commutes and r.epsilon_monodromy_commutes)
check("four-term exact",r.exact_four_term_q)
check("normalized split",r.epsilon_eta==2 and r.normalized_split_q)
print("\nB. Controls\n----------")
check("trivial",(r.trivial.h0_q,r.trivial.h1_q)==(2,2))
check("sign",(r.sign.h0_q,r.sign.h1_q)==(0,0))
check("characteristic two",r.char2_sign_homology==(1,1) and not r.char2_split_exists)
check("bounded claim",not r.general_sheaf_theorem_claimed)
check("controls",all(ok for _,ok in r.controls))
print("\nC. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
