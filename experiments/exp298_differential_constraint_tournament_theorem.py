#!/usr/bin/env python3
"""Experiment 298: Work-283 tournament and promoted theorem."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import differential_constraint_tournament_theorem as work  # noqa: E402
SOURCE_HASH="01b43f63a5a2654856f6075b4653d9ac7fd431693655b9aece518faf80a09b4f"; PARENT="34464e1"
SCOPE={"apoly/differential_constraint_tournament_theorem.py","experiments/exp298_differential_constraint_tournament_theorem.py","work-283.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check()
print("\nA. Frozen tournament\n--------------------")
check("report",work.verify_work283_report(r)); check("source",hashlib.sha256((ROOT/"apoly/differential_constraint_tournament_theorem.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("twelve source pins",len(r.source_pins)==12 and r.source_pins_ok); check("eleven evidence reports",len(r.evidence_report_digests)==11)
check("45-point rubric",r.criterion_weights==(6,6,6,5,5,5,5,4,3) and r.criterion_weight==45)
check("typed atlas selected",r.selected_identifier=="typed-differential-constraint-atlas" and r.selected_score==45)
check("ontology candidate vetoed",r.candidates[-1].total==45 and r.candidates[-1].fatal_veto)
print("\nB. Promoted theorem\n------------------")
check("generic d-square",r.generic.square_checks==15 and r.generic.square_failures==0)
check("generic simplex specialization",r.generic.specialization_checks==21 and r.generic.specialization_failures==0)
check("nine exact claims",r.exact_claim_count==9); check("two refuted boundaries",r.refuted_boundary_count==2)
check("types retained",not r.differentials_identified and not r.all_carriers_identified)
check("tournament after evidence",r.tournament_after_evidence)
print("\nC. Scope\n--------")
check("parent Work282",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
