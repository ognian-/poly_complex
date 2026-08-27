#!/usr/bin/env python3
"""Experiment 196: Work-181 semantic-state charter release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp196 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import semantic_state_charter as work  # noqa: E402


ROOT_COMMIT = "2f50a907b09e313030a1bff6b1a909459f1c8564"
EXPECTED_SOURCE_HASH = "55508c5b6377b424413fa2017be1289f365a5d572d76facf36af6644262cf543"
EXPECTED_SCOPE = {
    "apoly/semantic_state_charter.py",
    "experiments/exp196_semantic_state_charter.py",
    "work-181.md",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS, FAIL
    if condition is True:
        ATTACK_PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def git(*args: str) -> str:
    return subprocess.run(
        ("git", *args), cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.strip()


report = work.build_work181_semantic_state_charter_report()

section("A. Frozen evidence boundary")
source_hash = hashlib.sha256(
    (ROOT / "apoly/semantic_state_charter.py").read_bytes()
).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A identifier", report.identifier == work.WORK181_IDENTIFIER)
check("A report verifies", work.verify_work181_semantic_state_charter_report(report))
check("A report digest", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A eight narrow source pins", len(report.pins) == 8)
check("A source works exact", tuple(row.work for row in report.pins)
      == (170, 175, 178, 126, 136, 141, 144, 180))
check("A no predecessor replay", report.predecessor_replay_count == 0)

section("B. Typed interface")
field_names = tuple(row.name for row in report.fields)
check("B fourteen fields", len(field_names) == 14)
check("B fields unique", len(set(field_names)) == len(field_names))
for required in (
    "dependency", "ideal_category", "state", "cover_update", "guard",
    "diamond", "route_composite", "semantic_cell", "proof_cell",
    "diagram_map", "sharing_fold", "path_pair_cell", "metric", "index",
):
    check(f"B field {required}", required in field_names)
policies = Counter(row.inference_policy for row in report.fields)
check("B witnessed fields retained", policies["witnessed"] >= 1)
check("B proof separately supplied", next(
    row.inference_policy for row in report.fields if row.name == "proof_cell"
) == "separately-supplied")

section("C. Independent positive sectors")
check("C sector names", tuple(row.sector for row in report.sectors) == (
    work.SemanticSector.FACTOR, work.SemanticSector.EML,
))
check("C ideal counts", tuple(row.ideal_count for row in report.sectors) == (16, 5))
check("C route counts", tuple(row.complete_route_count for row in report.sectors) == (24, 2))
check("C distinct targets", len({row.target_signature for row in report.sectors}) == 2)
check("C both functors remain targets", all(
    row.functor_state is work.EvidenceState.TARGET for row in report.sectors
))
check("C only EML is guarded", tuple(row.guard_state for row in report.sectors) == (
    work.EvidenceState.NOT_APPLICABLE, work.EvidenceState.PRESENT,
))
check("C no invented functors", report.constructed_functor_count == 0)

section("D. Comparison boundaries")
check("D three controls", len(report.comparison_controls) == 3)
check("D reopening witnesses named", all(
    bool(row.reopening_witness) for row in report.comparison_controls
))
check("D proof boundary exact", report.comparison_controls[-1].absent_structure
      == "a proof-comparison 2-cell")
check("D no universal target", report.universal_target_claimed is False)

section("E. Non-Boolean candidate corpus")
check("E candidate counts", tuple(row.count for row in report.non_boolean_candidates)
      == (33, 9, 6, 1))
check("E native dimensions", tuple(row.admitted_dimension
      for row in report.non_boolean_candidates) == (2, 2, 2, 3))
check("E supplied fillers", tuple(row.supplied_filler
      for row in report.non_boolean_candidates) == (True, True, True, False))
check("E no premature selection", report.non_boolean_candidate_selected is False)
check("E no invented subdivision", report.constructed_non_boolean_subdivision_count == 0)

section("F. Discovery boundary and attacks")
check("F twelve-work plan", report.planned_works == tuple(range(181, 193)))
check("F governing rule", report.governing_rule == "freeze evidence, not ontology")
check("F ten nonclaims", len(report.nonclaims) == 10)
for label, rejected in work.focused_attacks(report):
    attack(f"F rejects {label}", rejected)

section("G. Lineage and scope")
ancestor = subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0
check("G rooted at Work 180", ancestor)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("G exact Work-181 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("G Work report present", (ROOT / "work-181.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
