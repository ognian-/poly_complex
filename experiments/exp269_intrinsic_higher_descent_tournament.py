#!/usr/bin/env python3
"""Experiment 269: Work-254 frozen intrinsic-higher-descent tournament."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp269 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import intrinsic_higher_descent_tournament as work  # noqa: E402


PARENT = "fc7131b"
SOURCE_HASH = "a989b15626fee63961543a883a9c5502370e3c68c67077297de852364aab78cf"
SCOPE = {
    "apoly/intrinsic_higher_descent_tournament.py",
    "experiments/exp269_intrinsic_higher_descent_tournament.py",
    "work-254.md",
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


r = work.self_check(); by = {row.identifier: row for row in r.candidates}
print("\nA. Frozen evidence and rubric\n----------------------------")
check("source hash", sha("apoly/intrinsic_higher_descent_tournament.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work254_report(r))
check("charter pin", r.charter_pin_ok)
check("Works 244--253 pinned", r.evidence_pins_ok
      and tuple(row.work for row in r.evidence) == tuple(range(244, 254)))
check("no evidence replay", not r.controls.evidence_builders_imported
      and not r.controls.evidence_reports_replayed)
check("eight frozen criteria", len(r.criteria) == 8)
check("35-point rubric", r.rubric_weight == 35)
check("rubric unchanged", not r.controls.rubric_changed_after_evidence)

print("\nB. Candidate scores\n-------------------")
check("eight formulations", len(r.candidates) == 8)
check("scores", tuple(row.score for row in r.candidates)
      == (35, 25, 12, 29, 31, 5, 18, 18))
check("bounded theorem perfect", by["bounded-intrinsic-cellular-higher-descent"].score == 35
      and by["bounded-intrinsic-cellular-higher-descent"].promotion_eligible)
check("coefficient overclaim vetoed", by["coefficient-reflecting-intrinsic-descent"].score == 31
      and not by["coefficient-reflecting-intrinsic-descent"].promotion_eligible
      and "projection" in by["coefficient-reflecting-intrinsic-descent"].fatal_falsifier)
check("history overclaim vetoed", by["history-reflecting-cellular-adapter"].fatal_falsifier
      is not None and not by["history-reflecting-cellular-adapter"].promotion_eligible)
check("generic descent vetoed", by["generic-cech-hyperdescent"].fatal_falsifier
      is not None)
check("metric classifier vetoed", by["dynamic-metric-classifier"].score == 5
      and by["dynamic-metric-classifier"].fatal_falsifier is not None)
check("tensor/ETP deferred", by["tensor-intrinsic-h"].status == "deferred-prototype"
      and by["native-etp-triple-h"].status == "deferred-prototype")
check("all reopening data retained", all(row.reopening_datum for row in r.candidates))

print("\nC. Selection controls\n---------------------")
check("unique 35-point selection", r.unique_selected and r.selected_score == 35
      and r.selected_identifier == "bounded-intrinsic-cellular-higher-descent")
check("no narrative override", not r.controls.narrative_overrode_score)
check("fatal evidence respected", not r.controls.fatal_falsifier_ignored)
check("losers retained", not r.controls.losing_paths_erased)
check("ontology/theorem not frozen", not r.controls.ontology_frozen
      and not r.controls.theorem_preclaimed)
check("Theory/Ledger 14 immutable", r.immutable_theory14_hash
      == "e37eafc0bee371c9e5a1511c1e0e7e3eec320c56078ba08f0474e1caaa2de50c"
      and r.immutable_ledger14_hash
      == "973eb52568fa115358e7817d206246239eb4432ab86c0e184456b0ab1d75e4ae")

print("\nD. Commit scope\n---------------")
check("parent Work253", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
