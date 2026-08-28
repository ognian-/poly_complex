#!/usr/bin/env python3
"""Experiment 300: Work-285 derived relative solution charter."""
from __future__ import annotations
import hashlib
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from apoly import derived_relative_solution_charter as charter  # noqa: E402

PARENT="422920aba0513ef5a8540e894e33190949e3dfa7"
SOURCE="0c1d41e70b22f0fec5dccd7a7f7c2c170b1cbfd121c8f96f11955f3523da51de"
SCOPE={"apoly/derived_relative_solution_charter.py",
       "experiments/exp300_derived_relative_solution_charter.py","work-285.md"}
passed=failed=0
def check(label,condition,detail=""):
    global passed,failed
    if condition is True: passed+=1; print("  [PASS] "+label)
    else: failed+=1; print("  [FAIL] "+label+": "+str(detail))
def sha(path): return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def git(*args):
    p=subprocess.run(("git",*args),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode==0 else ""

r=charter.self_check()
print("\nA. Frozen boundary\n-----------------")
check("source pin",sha("apoly/derived_relative_solution_charter.py")==SOURCE)
check("identifier",r.identifier==charter.WORK285_IDENTIFIER)
check("digest",r.digest==charter.EXPECTED_REPORT_DIGEST)
check("root",r.root_commit==PARENT)
check("sources",r.source_pins_ok and r.immutable_pins_ok)
check("eight typed interfaces",len(r.interfaces)==8 and len({x.signature for x in r.interfaces})==8)
check("seven charged/control fixtures",len(r.fixtures)==7)
check("fourteen linear probes",tuple(x.work for x in r.probes)==tuple(range(285,299)))
check("fifty-point tournament",r.criterion_weight==50)
check("six stop rules",len(r.stop_rules)==6)
check("tournament after evidence",r.controls.tournament_after_evidence)
check("fatal controls clear",not any(getattr(r.controls,n) for n in r.controls.__dataclass_fields__ if n not in {"tournament_after_evidence","digest"}))
check("governing rule",r.governing_rule=="freeze evidence, not ontology")

print("\nB. Commit scope\n---------------")
changed=set(filter(None,git("diff","--name-only",PARENT).splitlines())); changed.update(filter(None,git("ls-files","--others","--exclude-standard").splitlines()))
check("exact three-file scope",changed==SCOPE,sorted(changed^SCOPE))
check("no failures",failed==0,failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
