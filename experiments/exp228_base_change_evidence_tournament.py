#!/usr/bin/env python3
"""Experiment 228: Work-213 evidence tournament release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp228 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import base_change_evidence_tournament as work  # noqa: E402

PARENT = "4e3ef56204c95492ec526b898828251a3ed03a6f"
SOURCE_HASH = "9dd945da172517c2e4566fb86fe396538c8ace72c2167a9471f665af611af60c"
SCOPE = {"apoly/base_change_evidence_tournament.py",
         "experiments/exp228_base_change_evidence_tournament.py", "work-213.md"}
PASS = FAIL = ATTACK_PASS = 0


def section(x): print("\n" + x + "\n" + "-" * len(x))
def check(x, c, d=""):
    global PASS, FAIL
    if c is True: PASS += 1; print("  [PASS] " + x)
    else: FAIL += 1; print("  [FAIL] " + x + ": " + str(d))
def attack(x, c):
    global ATTACK_PASS
    check(x, c); ATTACK_PASS += c is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    p = subprocess.run(("git", *args), cwd=ROOT, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode == 0 else ""


r = work.build_work213_tournament_report()
section("A. Frozen tournament")
check("A source hash", sha("apoly/base_change_evidence_tournament.py") == SOURCE_HASH)
check("A identifier", r.identifier == work.WORK213_IDENTIFIER)
check("A verifies", work.verify_work213_tournament_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A eight pins", len(r.source_pins) == 8)
for path, expected in r.source_pins: check("A pin " + path, sha(path) == expected)
check("A seven probes", r.probe_count == 7)
check("A six declared lanes", r.lane_count == 6)
check("A factor aggregation explicit", r.lanes[0].works == (206, 211)
      and "aggregate" in r.lanes[0].aggregation_rule)

section("B. Frozen rubric")
check("B seven criteria", len(r.criteria) == 7)
check("B exact names/weights", r.criteria == work.CRITERIA)
check("B total twenty-five", r.criterion_weight_total == 25)
check("B seven evidence anchors", len(r.anchors) == 7)
check("B all positive/control", all(row.positive_count > 0 and row.falsifier_count > 0
      for row in r.anchors))

section("C. Lane scores")
expected = (("factor", 22, 2), ("eml", 22, 2),
            ("interacting-index", 24, 1), ("branch", 21, 4),
            ("proof", 18, 6), ("observer", 21, 4))
check("C score table", tuple((row.identifier, row.total, row.rank)
      for row in r.lanes) == expected)
for lane in r.lanes:
    check("C " + lane.identifier + " component count", len(lane.components) == 7)
    check("C " + lane.identifier + " bounded scores", all(
          0 <= row.points <= row.maximum for row in lane.components))
    check("C " + lane.identifier + " arithmetic", lane.total
          == sum(row.points for row in lane.components) and lane.maximum == 25)
check("C one selected", tuple(row.selected_for_deepening for row in r.lanes)
      == (False, False, True, False, False, False))
check("C selection census", (r.selected_lane_count,
      r.tied_runner_up_count) == (1, 2))

section("D. Promoted target, not theorem")
p = r.promotion_candidate
check("D selected index lane", p.selected_lane == "interacting-index"
      and p.selected_score == 24)
check("D runners factor/EML", p.runner_up_lanes == ("factor", "eml"))
check("D independent sectors", p.independent_witness_sectors
      == ("factor subdivision square", "guarded EML split square"))
check("D indexed source", p.indexed_corollary_source
      == "Work208 cyclic shared-incidence family")
check("D six hypotheses", len(p.mandatory_hypotheses) == 6)
check("D four conclusions", len(p.mandatory_conclusions) == 4)
check("D exclusions", p.excluded_fields == ("branch transport", "proof constructors",
      "factor completeness", "canonical cost", "dimension ontology"))
check("D three falsifiers", len(p.falsifier_requirements) == 3)
check("D not preclaimed", not p.theorem_already_claimed)

section("E. Controls, attacks, and scope")
check("E controls open", not any(asdict(r.controls).values()))
check("E four discoveries/eight nonclaims", len(r.discoveries) == 4
      and len(r.nonclaims) == 8)
for label, rejected in work.focused_attacks(r): attack("E rejects " + label, rejected)
check("E fifteen attacks", ATTACK_PASS == 15)
check("E descends Work212", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E immutable", not {"theory-11.md", "theorem-ledger-11.json"} & changed)
check("E no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
