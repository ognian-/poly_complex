#!/usr/bin/env python3
"""Experiment 245: Work-230 discovery charter gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp245 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherent_fiber_descent_charter as work  # noqa: E402


PARENT = "380d852"
SOURCE_HASH = "dccd85f91d11155ade7e2ea4c4459387f3e7348268e9947fd86692739434a8e7"
SCOPE = {
    "apoly/coherent_fiber_descent_charter.py",
    "experiments/exp245_coherent_fiber_descent_charter.py",
    "work-230.md",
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
print("\nA. Frozen frontier\n------------------")
check("source hash", sha("apoly/coherent_fiber_descent_charter.py") == SOURCE_HASH)
check("identifier", report.identifier == work.WORK230_IDENTIFIER)
check("digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work230_report(report))
check("four predecessor pins", len(report.source_pins) == 4 and report.source_pins_ok)
check("Theory/Ledger 13 immutable", len(report.immutable_pins) == 2
      and report.immutable_pins_ok)
check("four exact boundaries", len(report.boundaries) == 4)
check("kernel boundary retained", report.boundaries[0].identifier == "kernel"
      and "need not carry" in report.boundaries[0].frozen_evidence)
check("indexed gap retained", report.boundaries[1].identifier == "indexed-interface"
      and "no candidate" in report.boundaries[1].frozen_evidence)

print("\nB. Discovery order\n------------------")
check("Works 231--242", tuple(row.work for row in report.probes)
      == tuple(range(231, 243)))
check("two independent indexed carriers", {report.probes[2].identifier,
      report.probes[3].identifier} == {"factor-indexed-H", "eml-branch-indexed"})
check("three orthogonal probes", {row.identifier for row in report.probes[4:7]}
      == {"hdag-transition-fiber", "factor-etp-conormal", "support-geometry"})
check("tournament precedes promotion", report.probes[-3].identifier == "tournament"
      and report.probes[-2].identifier == "promotion")
check("every probe falsifiable", all(row.falsifier and row.cheap_fallback
      for row in report.probes))
check("32-point rubric", report.criterion_weight == 32)

print("\nC. Anti-bureaucracy and anti-ontology controls\n----------------------------------------------")
c = report.controls
check("no report replay", not c.predecessor_report_replayed)
check("no theorem preclaim", not c.theorem_preclaimed)
check("no ontology frozen", not c.ontology_frozen)
check("no literal kernel assumption", not c.literal_kernel_naturality_assumed)
check("no generic descent assumption", not c.generic_descent_assumed)
check("no inferred branch/metric meaning", not c.branch_semantics_inferred
      and not c.metric_semantics_inferred)
check("no canonical cost order", not c.cost_order_canonicalized)
check("failed results retained", not c.failed_results_erased)
check("evidence before tournament", c.tournament_after_evidence)
check("governing rule", report.governing_rule == "freeze evidence, not ontology")

print("\nD. Commit scope\n---------------")
check("parent Work229", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
