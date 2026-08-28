#!/usr/bin/env python3
"""Experiment 306: Work-291 dlog/EML/factor monodromy squares."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import dlog_eml_factor_monodromy as model  # noqa:E402
PARENT="8be7ef6";SOURCE="1c39a71a6519f2cb49aa399a9e9d0a6bc3af54a193eb53fa2db208c4cb311a31"
SCOPE={"apoly/dlog_eml_factor_monodromy.py","experiments/exp306_dlog_eml_factor_monodromy.py","work-291.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check();one=next(x for x in r.rows if x.winding==1)
print("\nA. Typed commuting squares\n-------------------------")
check("source",sha("apoly/dlog_eml_factor_monodromy.py")==SOURCE)
check("report",model.verify_work291_report(r))
for square in r.squares:check(square.identifier,square.checks==9 and square.failures==0)
check("45 checks",r.total_square_checks==45 and r.total_square_failures==0)
print("\nB. One-loop content\n------------------")
check("log/EML cocycles",(one.normalized_log_increment,one.normalized_eml_increment)==(1,-1))
check("root swap",one.root_permutation==((0,1),(1,0)))
check("factor swap",one.factor_order_permutation==one.root_permutation)
check("even lifted winding",r.source_loop_closes_root_sheet)
print("\nC. Nonreflection controls\n------------------------")
check("unordered factor forgets",r.unordered_factorization_forgets_monodromy)
check("principal branch fails",not r.principal_branch_reflects_continuation)
check("char2 fails",not r.char2_coefficient_reflects_topological_swap)
check("trivial cover fails",not r.trivial_cover_satisfies_root_parity_square)
check("controls",all(ok for _,ok in r.controls))
print("\nD. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
