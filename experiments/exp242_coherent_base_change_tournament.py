#!/usr/bin/env python3
"""Experiment 242: Work-227 preregistered tournament gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp242 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherent_base_change_tournament as work  # noqa: E402


PARENT = "8314561"
SOURCE_HASH = "d341214f0b2be732cef59becf947091a7be8e5e0f2e308dfc869be1c2971c1e5"
SCOPE = {
    "apoly/coherent_base_change_tournament.py",
    "experiments/exp242_coherent_base_change_tournament.py",
    "work-227.md",
}
THEORY12 = "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"
LEDGER12 = "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"
PASS = FAIL = ATTACK_PASS = 0


def section(label): print("\n" + label + "\n" + "-" * len(label))
def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))
def attack(label, condition):
    global ATTACK_PASS
    check(label, condition); ATTACK_PASS += condition is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.self_check()
coverage = {row.criterion: row for row in report.coverage}
promotion = {row.identifier: row for row in report.promotion_candidates}

section("A. Frozen evidence cut")
check("A source hash", sha("apoly/coherent_base_change_tournament.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK227_IDENTIFIER)
check("A verifies", work.verify_work227_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A all pins", report.pins_ok)
check("A charter pin", sha(report.charter_pin[0]) == report.charter_pin[1])
for path, expected in report.immutable_pins:
    check("A immutable " + path, sha(path) == expected)
check("A nine frozen artifacts", len(report.artifacts) == 9
      and tuple(row.work for row in report.artifacts) == tuple(range(218, 227)))
for artifact in report.artifacts:
    check("A pin W" + str(artifact.work), sha(artifact.source_path) == artifact.source_sha256)
check("A no predecessor replay", not any(row.predecessor_replayed for row in report.artifacts))

section("B. Preregistered scoring")
check("B eight criteria", len(report.criteria) == 8)
check("B frozen weights", tuple(row.weight for row in report.criteria)
      == (6, 5, 4, 4, 4, 3, 2, 2))
check("B total 30", report.total_weight == 30)
check("B binary full-or-zero", all(verdict.score in (0, next(c.weight
      for c in report.criteria if c.identifier == verdict.criterion))
      for lane in report.ranked_lanes for verdict in lane.verdicts))
check("B totals recompute", all(lane.total == sum(v.score for v in lane.verdicts)
      for lane in report.ranked_lanes))
check("B nine ranked lanes", report.lane_count == 9)
check("B rank totals", tuple(row.total for row in report.ranked_lanes)
      == (23, 23, 23, 23, 23, 22, 19, 19, 15))
check("B five-way tie visible", report.winner_count == 5
      and len(report.winner_lanes) == 5)
check("B every loser reopenable", all(row.retained_reopening_data
      for row in report.ranked_lanes))

section("C. Cross-lane coverage")
check("C exact correction broad", coverage["exact-correction"].support_count == 9)
check("C hypotheses broad", coverage["hypothesis-discrimination"].support_count == 9)
check("C recurrence honest", coverage["independent-recurrence"].support_count == 1
      and coverage["independent-recurrence"].generic_promotion)
check("C composition recurs", coverage["composition-coherence"].support_count == 5)
check("C decoration recurs", coverage["decoration-content"].support_count == 7)
check("C indexed bounded", coverage["interaction-descent"].support_count == 1
      and not coverage["interaction-descent"].generic_promotion)
check("C exact controls broad", coverage["obstruction-quality"].support_count == 9)
check("C all bounded", coverage["bounded-cost"].support_count == 9)
check("C seven generic one bounded", (report.generic_criterion_count,
      report.bounded_only_criterion_count) == (7, 1))

section("D. Tournament-after-theorem discipline")
check("D selected after score", report.selected_after_scoring)
check("D bare supported", promotion["bare-corrected-cone"].supported
      and not promotion["bare-corrected-cone"].selected)
check("D coherent spine supported", promotion["coherent-corrected-cone"].supported
      and not promotion["coherent-corrected-cone"].selected)
check("D largest exact selection", promotion["coherent-decorated-base-change"].supported
      and promotion["coherent-decorated-base-change"].selected
      and report.selected_theorem == "coherent-decorated-base-change")
check("D universal expansion rejected",
      not promotion["universal-all-decoration-base-change"].supported)
check("D first failed datum", report.first_rejected_expansion
      == "the lazy-indexed-correction extraction query has no admissible candidate")
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D sixteen attacks", ATTACK_PASS == 16)

section("E. Exact scope")
check("E parent Work226", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E ten nonclaims", len(report.nonclaims) == 10)
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
