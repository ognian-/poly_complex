#!/usr/bin/env python3
"""Experiment 295: Work-280 EML/fold forward and reverse AD."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import eml_fold_forward_reverse_ad as work  # noqa: E402
SOURCE_HASH="2d30d39a5c23731b4a0fee40fb6a0d9d91736b171572f62d2af9866dc0343b69"; PARENT="754f5ab"
SCOPE={"apoly/eml_fold_forward_reverse_ad.py","experiments/exp295_eml_fold_forward_reverse_ad.py","work-280.md"}
passed=failed=0
def check(label,condition,detail=""):
 global passed,failed
 if condition is True: passed+=1; print("  [PASS] "+label)
 else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def git(*args):
 p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""
r=work.self_check(); panels=(r.eml_panel,r.diagonal_eml_panel,r.polynomial_occurrence_panel)
print("\nA. Forward/reverse duality\n-------------------------")
check("report",work.verify_work280_report(r)); check("source",hashlib.sha256((ROOT/"apoly/eml_fold_forward_reverse_ad.py").read_bytes()).hexdigest()==SOURCE_HASH)
check("three panels",tuple(len(p.occurrences) for p in panels)==(2,2,3))
check("transpose pairings",all(p.transpose_pairing_exact for p in panels))
check("diagonal forward sum",r.diagonal_forward_sum_exact); check("diagonal reverse sum",r.diagonal_reverse_sum_exact)
check("polynomial fold gives 15",r.polynomial_occurrence_panel.folded_adjoint=="15")
check("last-write controls rejected",all(p.overwrite_rejected for p in panels))
print("\nB. Typed provenance\n-------------------")
check("same value/different tangent",r.same_value_different_tangent_detected)
check("exp/ODE first jet",r.exp_ode_first_jet_agree); check("six provenance fields",len(r.provenance_fields)==6)
check("bounded, not categorical",not r.reverse_category_claimed); check("safe-real guard",r.eml_domain=="y>0")
print("\nC. Scope\n--------")
check("parent Work279",subprocess.run(("git","merge-base","--is-ancestor",PARENT,"HEAD"),cwd=ROOT).returncode==0)
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact scope",changed==SCOPE,sorted(changed^SCOPE)); check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
