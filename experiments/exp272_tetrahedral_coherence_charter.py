#!/usr/bin/env python3
"""Experiment 272: Work-257 tetrahedral-coherence charter gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp272 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import tetrahedral_coherence_charter as work  # noqa: E402


PARENT = "7e38d75"
SOURCE_HASH = "b2a495507af3b71dce4c0b16086e4b8936c5b93f5e11ac4f14795f1a010e71c9"
SCOPE = {
    "apoly/tetrahedral_coherence_charter.py",
    "experiments/exp272_tetrahedral_coherence_charter.py",
    "work-257.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check()
print("\nA. Frozen evidence boundary\n---------------------------")
check("source hash", sha("apoly/tetrahedral_coherence_charter.py") == SOURCE_HASH)
check("identifier and digest", r.identifier == work.WORK257_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work257_report(r))
check("eight source pins", len(r.source_pins) == 8 and r.source_pins_ok)
check("Theory/Ledger 15 immutable", len(r.immutable_pins) == 2
      and r.immutable_pins_ok)

print("\nB. One dimension higher\n-----------------------")
check("Q/H/K degrees", tuple((x.degree, x.datum) for x in r.laws)
      == ((1, "Q"), (2, "H"), (3, "K")))
check("alternating graded signs", tuple(x.equation for x in r.laws)
      == ("delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd"))
check("six exact boundaries", len(r.boundaries) == 6)
check("five candidate paths", {x.identifier for x in r.candidates}
      == {"oriented-cellular-tetrahedron", "taylor-factor-simplex",
          "native-etp-higher-proof", "eml-branch-homotopy",
          "hdag-joint-history-3-event"})
check("every candidate falsifiable", all(x.falsifier and x.fallback
      for x in r.candidates))
check("Works 258--270", tuple(x.work for x in r.probes) == tuple(range(258, 271)))
check("42-point rubric", r.criterion_weight == 42 and len(r.criteria) == 9)

print("\nC. Discovery controls\n---------------------")
c = r.controls
check("no replay", not c.predecessor_builder_executed
      and not c.predecessor_experiment_replayed)
check("no preclaim or automatic K", not c.theorem_preclaimed
      and not c.automatic_k_assumed)
check("no generic or inferred semantics", not c.generic_hyperdescent_assumed
      and not c.semantic_meaning_inferred)
check("candidates may fail", not c.all_candidates_forced_to_succeed
      and not c.failed_candidate_erased)
check("no reflection or metric assumption", not c.coefficient_reflection_assumed
      and not c.metric_classification_assumed)
check("no speed or ontology claim", not c.hardware_speed_claimed
      and not c.operation_per_dimension_frozen)
check("tournament after evidence", c.tournament_after_evidence)
check("governing rule", r.governing_rule == "freeze evidence, not ontology")

print("\nD. Commit scope\n---------------")
check("parent Work256", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
