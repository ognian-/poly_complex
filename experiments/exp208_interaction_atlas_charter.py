#!/usr/bin/env python3
"""Experiment 208: Work-193 interaction-atlas charter release gate."""

from __future__ import annotations

from collections import Counter
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp208 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import interaction_atlas_charter as work  # noqa: E402


ROOT_COMMIT = "6edd564ed8b1af450133fb628677c0779b3cb31e"
EXPECTED_SOURCE_HASH = "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4"
EXPECTED_SCOPE = {
    "apoly/interaction_atlas_charter.py",
    "experiments/exp208_interaction_atlas_charter.py",
    "work-193.md",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print("\n" + title + "\n" + "-" * len(title))


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS, FAIL
    if condition is True:
        ATTACK_PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def git(*arguments: str) -> str:
    completed = subprocess.run(
        ("git", *arguments), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if completed.returncode:
        return ""
    return completed.stdout.strip()


report = work.build_work193_interaction_atlas_charter_report()

section("A. Frozen evidence boundary")
source_hash = hashlib.sha256(
    (ROOT / "apoly/interaction_atlas_charter.py").read_bytes()
).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A identifier", report.identifier == work.WORK193_IDENTIFIER)
check("A report verifies", work.verify_work193_interaction_atlas_charter_report(report))
check("A report digest", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A thirteen narrow source pins", len(report.source_pins) == 13)
check("A source works exact", tuple(pin.work for pin in report.source_pins) == (
    126, 136, 144, 150, 151, 166, 183, 184, 186, 187, 188, 189, 192,
))
check("A two immutable documents", len(report.document_pins) == 2)
for pin in report.source_pins:
    source = (ROOT / pin.path).read_text()
    check("A pin hash " + pin.path,
          hashlib.sha256((ROOT / pin.path).read_bytes()).hexdigest() == pin.sha256)
    check("A pin constants " + pin.path,
          pin.report_identifier in source and pin.report_digest in source)
for pin in report.document_pins:
    check("A document immutable " + pin.path, not pin.mutation_permitted)
    check("A document hash " + pin.path,
          hashlib.sha256((ROOT / pin.path).read_bytes()).hexdigest() == pin.sha256)
check("A no predecessor replay", report.predecessor_replay_count == 0)

section("B. Carrier-over-state interface")
names = tuple(field.name for field in report.fields)
check("B eighteen fields", len(names) == 18)
check("B fields unique", len(names) == len(set(names)))
for required in (
    "dependency_base", "semantic_state", "displayed_totalization",
    "projection", "source_history", "joint_display", "representation_fold",
    "native_cell", "semantic_cell", "proof_cell", "integral_chain",
    "branch_local_system", "factor_observable", "fold_defect", "metric_cost",
    "symbolic_index", "comparison_evidence", "evidence_scope",
):
    check("B field " + required, required in names)
check("B totalization remains constructed target", next(
    row.admission_policy for row in report.fields
    if row.name == "displayed_totalization"
) == "constructed-and-checked")
check("B no fibration claim", "not-called-fibration" in next(
    row.admission_policy for row in report.fields if row.name == "projection"
))

section("C. Shared panels")
check("C two panels", len(report.panels) == 2)
check("C panel kinds", tuple(row.kind for row in report.panels) == (
    work.PanelKind.ALGEBRAIC, work.PanelKind.ANALYTIC,
))
check("C panels remain targets", all(
    row.state is work.EvidenceState.TARGET for row in report.panels
))
check("C nonconstant target explicit", any(
    "nonconstant" in target for target in report.panels[0].construction_targets
))
check("C branch target explicit", any(
    "loop" in target for target in report.panels[1].construction_targets
))
check("C controls retained", all(
    len(row.load_bearing_controls) >= 2 for row in report.panels
))

section("D. Adapter and cell admission")
check("D twelve adapter obligations", len(report.adapter_obligations) == 12)
check("D unique adapter ids", len({row.identifier for row in report.adapter_obligations}) == 12)
check("D eight cell kinds", len(report.cell_admission_rules) == 8)
check("D cell kinds unique", len({row.cell_kind for row in report.cell_admission_rules}) == 8)
check("D proof separately witnessed", "proof constructor" in next(
    row.required_witnesses for row in report.cell_admission_rules
    if row.cell_kind == "proof"
))
check("D integral d2 check", "d squared equals zero" in next(
    row.required_witnesses for row in report.cell_admission_rules
    if row.cell_kind == "integral-chain"
))
check("D no base-cell lift inference", "does not lift" in next(
    row.forbidden_inference for row in report.cell_admission_rules
    if row.cell_kind == "displayed-comparison"
))

section("E. Controls and orthogonal lanes")
check("E seven controls", len(report.controls) == 7)
check("E reopening witnesses", all(row.reopening_witness for row in report.controls))
check("E seven lanes", len(report.probe_lanes) == 7)
check("E works 194 through 200", tuple(row.work for row in report.probe_lanes)
      == tuple(range(194, 201)))
check("E lane kinds complete", tuple(row.kind for row in report.probe_lanes)
      == tuple(work.ProbeKind))
check("E lanes remain targets", all(
    row.state is work.EvidenceState.TARGET for row in report.probe_lanes
))

section("F. Tournament and promotion discipline")
check("F seven criteria", len(report.tournament_criteria) == 7)
check("F criterion weights total 25",
      sum(row.weight for row in report.tournament_criteria) == 25)
weights = {row.name: row.weight for row in report.tournament_criteria}
check("F interaction and exactness lead",
      weights["literal-interaction"] == weights["exactness"] == 5)
check("F six promotion rules", len(report.promotion_rules) == 6)
check("F two-sector rule", "at least two" in report.promotion_rules[0].requirement)
check("F tournament before deepening", report.promotion_rules[-1].identifier
      == "P6-tournament-first")
check("F no selected winner", report.selected_tournament_winner_count == 0)
check("F no promoted theorem", report.promoted_interaction_theorem_count == 0)

section("G. Falsifiers and attacks")
check("G fourteen falsifiers", len(report.falsifiers) == 14)
check("G falsifier ids unique", len({row.identifier for row in report.falsifiers}) == 14)
check("G every falsifier reopenable", all(row.reopening_witness for row in report.falsifiers))
check("G fourteen nonclaims", len(report.nonclaims) == 14)
check("G no ontology", not report.ontology_claimed)
check("G no premature constructions", (
    report.constructed_totalization_count,
    report.constructed_interacting_patch_count,
    report.computed_monodromy_count,
    report.constructed_proof_filler_count,
    report.promoted_factor_invariant_count,
) == (0, 0, 0, 0, 0))
for label, rejected in work.focused_attacks(report):
    attack("G rejects " + label, rejected)

section("H. Lineage and exact scope")
check("H twelve-work plan", report.planned_works == tuple(range(193, 205)))
check("H governing rule", report.governing_rule == "freeze evidence, not ontology")
ancestor = subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0
check("H rooted at Work 192", ancestor)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
changed.update(filter(None, git(
    "ls-files", "--others", "--exclude-standard",
).splitlines()))
check("H exact Work-193 scope", changed == EXPECTED_SCOPE, sorted(changed ^ EXPECTED_SCOPE))
check("H Work report present", (ROOT / "work-193.md").is_file())
check("H predecessor theory absent from diff", not {
    "theory-10.md", "theorem-ledger-10.json",
} & changed)
check("H fourteen attacks rejected", ATTACK_PASS == 14, ATTACK_PASS)
check("H no failures", FAIL == 0, FAIL)

print("\nResult: " + str(PASS) + " passed, " + str(FAIL)
      + " failed; " + str(ATTACK_PASS) + " attacks rejected")
if FAIL:
    raise SystemExit(1)
