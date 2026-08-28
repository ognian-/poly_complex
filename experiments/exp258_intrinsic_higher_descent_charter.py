#!/usr/bin/env python3
"""Experiment 258: Work-243 intrinsic-higher-descent charter gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp258 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import intrinsic_higher_descent_charter as work  # noqa: E402


PARENT = "a3c794b"
SOURCE_HASH = "3ed37a7504dc8510fb40a16fc7fba5721dafa904511e57f2d64b3180184a3cfd"
SCOPE = {
    "apoly/intrinsic_higher_descent_charter.py",
    "experiments/exp258_intrinsic_higher_descent_charter.py",
    "work-243.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.self_check()
print("\nA. Evidence boundary\n--------------------")
check("source hash", sha("apoly/intrinsic_higher_descent_charter.py") == SOURCE_HASH)
check("identifier", report.identifier == work.WORK243_IDENTIFIER)
check("digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work243_report(report))
check("seven trusted source pins", len(report.source_pins) == 7 and report.source_pins_ok)
check("Theory/Ledger 14 immutable", len(report.immutable_pins) == 2
      and report.immutable_pins_ok)
check("five exact boundaries", len(report.boundaries) == 5)

print("\nB. Creative competition\n-----------------------")
check("three candidate lineages", {row.identifier for row in report.candidates}
      == {"oriented-cellular-stokes", "tensor-contraction", "native-etp-proof"})
check("candidate falsifiers", all(row.falsifier and row.fallback
      for row in report.candidates))
check("Works 244--256", tuple(row.work for row in report.probes)
      == tuple(range(244, 257)))
check("candidate screen first", report.probes[0].identifier == "candidate-screen")
check("triple before coefficients", report.probes[2].identifier == "triple-overlap"
      and report.probes[4].identifier == "coefficient-triple")
check("three transfer probes", {row.identifier for row in report.probes[6:9]}
      == {"three-carrier-recurrence", "hdag-transfer", "dynamic-geometry"})
check("tournament then theorem", report.probes[-3].identifier == "tournament"
      and report.probes[-2].identifier == "promotion")
check("every probe falsifiable", all(row.falsifier and row.cheap_fallback
      for row in report.probes))
check("35-point rubric", report.criterion_weight == 35)

print("\nC. Anti-ontology controls\n-------------------------")
c = report.controls
check("no replay or theorem preclaim", not c.predecessor_report_replayed
      and not c.theorem_preclaimed)
check("no ontology or automatic H", not c.ontology_frozen and not c.automatic_H_assumed)
check("no generic semantic descent", not c.generic_descent_assumed
      and not c.semantic_meaning_inferred)
check("no reflection or metric classifier", not c.coefficient_reflection_assumed
      and not c.metric_classification_assumed)
check("failed candidates retained", not c.failed_candidate_erased)
check("evidence precedes tournament", c.tournament_after_evidence)
check("governing rule", report.governing_rule == "freeze evidence, not ontology")

print("\nD. Commit scope\n---------------")
check("parent Work242", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
