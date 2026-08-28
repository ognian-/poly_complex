#!/usr/bin/env python3
"""Experiment 216: Work-201 evidence-tournament release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp216 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from apoly import interaction_evidence_tournament as work  # noqa: E402

PARENT = "943486e"
SOURCE_HASH = "840e2bb34e427ea69b00461690d837dd60bbfdc85abc98178264555daace5e82"
SCOPE = {"apoly/interaction_evidence_tournament.py",
         "experiments/exp216_interaction_evidence_tournament.py", "work-201.md"}
PASS = FAIL = ATTACK_PASS = 0

def section(x): print("\n" + x + "\n" + "-" * len(x))
def check(x, c, d=""):
    global PASS, FAIL
    if c is True: PASS += 1; print("  [PASS] " + x)
    else: FAIL += 1; print("  [FAIL] " + x + ": " + str(d))
def attack(x, c):
    global ATTACK_PASS
    check(x, c); ATTACK_PASS += c is True
def git(*args):
    p = subprocess.run(("git", *args), cwd=ROOT, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode == 0 else ""

r = work.build_work201_interaction_evidence_tournament_report()
section("A. Frozen tournament cut")
h = hashlib.sha256((ROOT / "apoly/interaction_evidence_tournament.py").read_bytes()).hexdigest()
check("A source hash", h == SOURCE_HASH, h)
check("A identifier", r.identifier == work.WORK201_IDENTIFIER)
check("A report verifies", work.verify_work201_interaction_evidence_tournament_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A eight pins", len(r.source_pins) == 8)
for path, expected in r.source_pins:
    check("A pin " + path, hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected)

section("B. Preregistered rubric")
check("B charter pinned", r.charter_identifier
      == "Coh_poly/work193-interaction-atlas-charter/v1"
      and r.charter_digest == "881d6bc5e656989067e669fedcdc04540ade2b5d322599bd79a0bd4443a129bb")
check("B seven criteria", len(r.rubrics) == 7)
check("B exact weights", tuple((row.name, row.maximum) for row in r.rubrics) == (
      ("literal-interaction", 5), ("exactness", 5),
      ("cross-sector-recurrence", 4), ("obstruction-quality", 4),
      ("novelty", 3), ("symbolic-liftability", 2),
      ("implementation-cost", 2)))
check("B total weight", r.total_weight == 25)
check("B operational grades explicit", all(row.operational_grade for row in r.rubrics))

section("C. Seven standings")
by = {row.lane: row for row in r.standings}
expected = {
    "displayed-totalization": ((5, 5, 2, 4, 2, 2, 2), 22, 4),
    "native-directed-incidence": ((4, 5, 1, 4, 3, 2, 2), 21, 6),
    "branch-local-system": ((5, 5, 2, 4, 3, 1, 2), 22, 4),
    "etp-proof-boundary": ((4, 5, 2, 4, 3, 1, 2), 21, 6),
    "valuation-factor-geometry": ((4, 5, 3, 4, 3, 2, 2), 23, 3),
    "fold-relative-topology": ((5, 5, 3, 4, 3, 2, 2), 24, 1),
    "metric-stability-cost": ((5, 4, 4, 4, 3, 2, 2), 24, 1),
}
check("C seven lanes", set(by) == set(expected))
for lane, (vector, total, rank) in expected.items():
    row = by[lane]
    check("C " + lane, row.score_vector == vector and row.total == total
          and row.competition_rank == rank)
check("C evidence per score", all(len(row.scores) == 7
      and all(score.evidence for score in row.scores) for row in r.standings))

section("D. Pareto selection")
check("D frontier", r.pareto_frontier
      == ("fold-relative-topology", "metric-stability-cost"))
check("D selected exactly frontier", r.selected_lanes == r.pareto_frontier)
check("D selected flags", all(by[lane].selected_for_deepening
      and by[lane].pareto_frontier for lane in r.selected_lanes))
check("D nonwinners retained", all(row.losing_lane_retained
      and not row.permanently_rejected for row in r.standings
      if not row.selected_for_deepening))
check("D factor remains supporting", by["valuation-factor-geometry"].total == 23
      and not by["valuation-factor-geometry"].permanently_rejected)

section("E. Sensitivity and directive")
sense = {row.omitted_criterion: row for row in r.sensitivity}
check("E seven leave-one-out rows", len(sense) == 7)
check("E factor joins without interaction", sense["literal-interaction"].winner_lanes
      == ("valuation-factor-geometry", "fold-relative-topology",
          "metric-stability-cost")
      and sense["literal-interaction"].factor_lane_joins_frontier)
check("E every deletion has winner", all(row.winner_lanes for row in r.sensitivity))
d = r.directive
check("E selected pair bound", d.selected_lanes == r.selected_lanes)
check("E supporting factor lane", d.supporting_lane == "valuation-factor-geometry")
check("E named diagonal interaction", d.interaction_name == "typed diagonal occurrence fold")
check("E factor instance", "xL*y+xR*z" in d.factor_instance)
check("E EML instance", "exp(uL)-log(uR)" in d.eml_instance)
check("E chain hypothesis", "acyclic integral kernel" in d.chain_hypothesis)
check("E stability hypothesis", "triangle inequality" in d.stability_hypothesis)
check("E lazy target", "lazy Map_N" in d.symbolic_lift_target)
check("E bounded retry", "largest exact subset" in d.bounded_retry_rule)
check("E four overreaches rejected", len(d.rejected_overreach) == 4)

section("F. Controls and attacks")
check("F all lanes retained", r.retained_lane_count == 7)
check("F none rejected", r.permanently_rejected_lane_count == 0)
check("F no premature theorem", r.theorem_claim_count == 0)
check("F controls remain open", not any(asdict(r.controls).values()))
check("F seven nonclaims", len(r.nonclaims) == 7)
for label, rejected in work.focused_attacks(r): attack("F rejects " + label, rejected)

section("G. Lineage and scope")
check("G descends Work200", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("G exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("G report", (ROOT / "work-201.md").is_file())
check("G immutable", not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("G attacks", ATTACK_PASS == 13)
check("G no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
