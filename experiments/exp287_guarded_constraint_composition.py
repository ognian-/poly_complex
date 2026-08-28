#!/usr/bin/env python3
"""Experiment 287: Work-272 guarded constraint composition."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import guarded_constraint_composition as work  # noqa: E402

SOURCE_HASH = "6d6bccb90fb1a07f7eaff9d40a593783ac2302b1b8c3460719ae2df1909aaf14"
PARENT = "7e8f74c"
SCOPE = {"apoly/guarded_constraint_composition.py",
         "experiments/exp287_guarded_constraint_composition.py", "work-272.md"}
passed = failed = 0


def check(label, condition, detail=""):
    global passed, failed
    if condition is True:
        passed += 1; print("  [PASS] " + label)
    else:
        failed += 1; print("  [FAIL] " + label + ": " + str(detail))


def git(*args):
    p = subprocess.run(("git", *args), cwd=ROOT, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode == 0 else ""


r = work.self_check()
print("\nA. Guarded relations\n--------------------")
check("report", work.verify_work272_report(r))
check("source", hashlib.sha256((ROOT / "apoly/guarded_constraint_composition.py").read_bytes()).hexdigest() == SOURCE_HASH)
check("local counts", (r.inverse_count, r.add_count) == (4, 25))
check("existential join", r.composed_count == 20 and r.composed_equals_direct)
check("relational associativity", r.associative_composition and r.triple_count == 20)
check("independent occurrence control", r.independent_count == 100 and r.copying_changes_relation)
print("\nB. Projection is not closure\n----------------------------")
check("zero elimination ideal", r.elimination_ideal_generators == ())
check("punctured finite projection", r.finite_projection == (1, 2, 3, 4))
check("closure adds zero", r.closure_adds_zero)
check("guard retained", r.guard_retained)
check("reopening boundaries", len(r.nonclaims) == 3)
print("\nC. Scope\n--------")
check("parent Work271", subprocess.run(("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", failed == 0, failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed: raise SystemExit(1)
