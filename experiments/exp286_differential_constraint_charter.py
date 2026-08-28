#!/usr/bin/env python3
"""Experiment 286: Work-271 differential-constraint charter gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp286 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import differential_constraint_charter as work  # noqa: E402


PARENT = "10d0eaf"
SOURCE_HASH = "af8d5f2b8a5fdeeab74b4c7a9a37e09c8e003a62897a20a781a4eced82dddbfb"
SCOPE = {
    "apoly/differential_constraint_charter.py",
    "experiments/exp286_differential_constraint_charter.py",
    "work-271.md",
}
passed = failed = 0


def check(label: str, condition: bool, detail: object = "") -> None:
    global passed, failed
    if condition is True:
        passed += 1
        print(f"  [PASS] {label}")
    else:
        failed += 1
        print(f"  [FAIL] {label}: {detail}")


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args: str) -> str:
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check()
print("\nA. Frozen boundary\n------------------")
check("source hash", sha("apoly/differential_constraint_charter.py") == SOURCE_HASH)
check("identifier and digest", r.identifier == work.WORK271_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work271_report(r))
check("eight predecessor sources", len(r.source_pins) == 8 and r.source_pins_ok)
check("Theory/Ledger 16 immutable", len(r.immutable_pins) == 2 and r.immutable_pins_ok)

print("\nB. Typed discovery surface\n--------------------------")
check("six distinct typed operators", len(r.operators) == 6
      and len({x.type_signature for x in r.operators}) == 6)
check("no operator is an integration inverse", all(
      "inverse" not in x.defining_law for x in r.operators))
check("five positive and negative fixtures", len(r.fixtures) == 5
      and all(x.positive_evidence and x.falsifier for x in r.fixtures))
check("regular and singular fixtures separate", {x.identifier for x in r.fixtures}
      >= {"regular-localized", "branched-singular", "nonregular-sequence"})
check("Works 271--284", tuple(x.work for x in r.probes) == tuple(range(271, 285)))
check("every probe has fatal control", all(x.fatal_control for x in r.probes))
check("45-point tournament", r.criterion_weight == 45 and len(r.criteria) == 9)

print("\nC. Discovery controls\n---------------------")
c = r.controls
check("no replay or preclaim", not c.prior_experiment_replayed
      and not c.theorem_preclaimed)
check("differentials remain typed", not c.differentials_conflated)
check("domains and singularities survive", not c.domains_erased
      and not c.singularity_divided_away)
check("nonregular is not resolution", not c.nonregular_called_resolution)
check("formal jet is not analytic existence", not c.analytic_ode_existence_claimed)
check("Stokes is not indefinite integration", not c.indefinite_integration_claimed)
check("carrier types retained", not c.all_carriers_identified)
check("failed paths remain reopenable", not c.failed_path_frozen_permanently)
check("tournament follows evidence", c.tournament_after_evidence)
check("governing rule", r.governing_rule == "freeze evidence, not ontology")

print("\nD. Commit scope\n---------------")
check("parent Work270", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", failed == 0, failed)
print(f"\nResult: {passed} passed, {failed} failed")
if failed:
    raise SystemExit(1)
