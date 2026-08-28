#!/usr/bin/env python3
"""Experiment 308: Work-293 bounded factor/ETP admission."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import nonregular_factor_etp_admission as model  # noqa:E402
PARENT="2b8c982";SOURCE="d359a99002e756e91c6f95efd35e0d97480a731fdda505ad13cbeda32c9a3e88"
SCOPE={"apoly/nonregular_factor_etp_admission.py","experiments/exp308_nonregular_factor_etp_admission.py","work-293.md"}
P=F=0
def check(l,c,d=""):
 global P,F
 if c is True:P+=1;print("  [PASS] "+l)
 else:F+=1;print("  [FAIL] "+l+": "+str(d))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def git(*a):
 p=subprocess.run(("git",*a),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE);return p.stdout.strip() if p.returncode==0 else ""
r=model.self_check()
print("\nA. Native factor trace\n---------------------")
check("source",sha("apoly/nonregular_factor_etp_admission.py")==SOURCE)
check("report",model.verify_work293_report(r))
check("source pins",r.source_pins_ok)
check("cycle",r.trace.cycle_exact and r.factor_trace_proves_cycle)
check("boundary factor",r.trace.boundary_factor_exact)
check("nonboundary witness",r.trace.primitive_nondivisibility_exact)
check("wrong sign",r.wrong_sign_rejected)
print("\nB. ETP admission boundary\n------------------------")
for row in r.attempts:check(row.identifier,not row.admitted and bool(row.rejection))
check("no manufactured cell",not r.etp_proof_cell_admitted and not r.proof_meaning_manufactured)
check("precise constructor",r.missing.identifier=="missing/polynomial-syzygy-proof-cell/v1" and not r.missing.supplied_now)
check("reopening data",r.exact_reopening_data_published)
check("controls",all(ok for _,ok in r.controls))
print("\nC. Scope\n--------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines()));changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE));check("no failures",F==0,F)
print(f"\nResult: {P} passed, {F} failed")
if F:raise SystemExit(1)
