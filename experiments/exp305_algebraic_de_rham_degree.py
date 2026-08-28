#!/usr/bin/env python3
"""Experiment 305: Work-290 algebraic de Rham and cellular degree."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import algebraic_de_rham_degree as model  # noqa:E402
PARENT="af7baf6";SOURCE="371db400a1c80812f9323f0522af8c0ddae4b7be8c7d262bae66f78d9803497d"
SCOPE={"apoly/algebraic_de_rham_degree.py","experiments/exp305_algebraic_de_rham_degree.py","work-290.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check()
print("\nA. Bounded de Rham normal forms\n------------------------------")
check("source",sha("apoly/algebraic_de_rham_degree.py")==SOURCE)
check("report",model.verify_work290_report(r))
check("Q H0/H1",(r.q_h0_dimension,r.q_h1_dimension)==(1,1))
check("normal forms",r.q_h0_normal_form=="constant term" and r.q_h1_normal_form=="residue * dt/t")
check("primitives",all(p is not None for m,p in r.primitive_table if m!=-1))
check("chain rule",r.derivative_pullback_checks==9)
print("\nB. Degree comparison\n--------------------")
check("dlog degree",r.pullback_dlog_coefficient==r.de_rham_h1_degree==2)
check("cellular degree",r.cellular_h1_degree==2)
check("period square",r.period_naturality and r.normalized_pairing_pullback==r.normalized_pairing_pushforward)
print("\nC. Characteristic control\n------------------------")
check("char2 enlarged",r.char2_homology==(5,5))
check("char2 square",r.char2_square_commutes and r.char2_pullback_dlog==0)
check("nonfaithful",r.characteristic_forgets_integer_degree)
check("controls",all(ok for _,ok in r.controls))
print("\nD. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
