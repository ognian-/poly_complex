#!/usr/bin/env python3
"""Experiment 201: Work-186 semantic/proof comparison release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp201 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import eml_semantic_state as emlstate  # noqa: E402
from apoly import factor_semantic_state as factor  # noqa: E402
from apoly import semantic_proof_comparisons as work  # noqa: E402


ROOT_COMMIT = "74e3e29"
EXPECTED_SOURCE_HASH = "a4a5c07dcf2accb856307ef9fecf6a47da9cbc0b773ba67317d27894b195f5da"
EXPECTED_SCOPE = {
    "apoly/semantic_proof_comparisons.py",
    "experiments/exp201_semantic_proof_comparisons.py",
    "work-186.md",
}
PASS = FAIL = ATTACK_PASS = 0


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
    return subprocess.run(("git", *args), cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()


report = work.build_work186_semantic_proof_comparisons_report()

section("A. Frozen comparison surface")
source_hash = hashlib.sha256((ROOT / "apoly/semantic_proof_comparisons.py").read_bytes()).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A report verifies", work.verify_work186_semantic_proof_comparisons_report(report))
check("A identifier exact", report.identifier == work.WORK186_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A five narrow pins", len(report.source_pins) == 5)

section("B. Factor semantic comparison cells")
factor_row = report.factor
check("B 24 state squares", factor_row.state_square_count == 24)
check("B 24 semantic cells", factor_row.comparison_cell_count == 24)
check("B 864 exact guarded inputs", factor_row.guarded_input_checks == 864)
check("B no comparison failure", factor_row.comparison_failures == 0)
check("B six event-word shapes", factor_row.distinct_boundary_word_pairs == 6)
check("B no proof inference", factor_row.proof_cells_inferred == 0)

section("C. EML semantic comparison cell")
eml_row = report.eml
check("C one state square", eml_row.state_square_count == 1)
check("C one semantic cell", eml_row.comparison_cell_count == 1)
check("C seven guarded inputs", eml_row.guarded_input_checks == 7)
check("C no comparison failure", eml_row.comparison_failures == 0)
check("C route words retained", eml_row.distinct_boundary_word_pairs == 1)
check("C no proof inference", eml_row.proof_cells_inferred == 0)

section("D. Literal Work-126 proof inventory")
proof = report.proof_inventory
check("D 22 named paths", proof.named_paths == 22)
check("D two parallel families", proof.parallel_family_count == 2)
check("D exactly one declared cell", proof.declared_comparison_cell_count == 1)
check("D no endpoint factory", proof.endpoint_cell_factory_exists is False)
check("D macro cell verifies", proof.macro_expansion_cell_valid)
check("D macro boundary typed", proof.macro_boundary_kind
      == "named macro versus its literal two-step expansion")
check("D two four-step Peiffer paths", (proof.peiffer_path_count,
      proof.peiffer_path_lengths) == (2, (4, 4)))
check("D Peiffer paths distinct", proof.peiffer_paths_distinct)
check("D no declared Peiffer match", proof.peiffer_declared_cell_matches == 0)
check("D schedule square but no proof cell", proof.peiffer_state_square_present
      and not proof.peiffer_proof_cell_present)

section("E. Adapter decision matrix")
check("E four decisions", len(report.decisions) == 4)
check("E three semantic cells", sum(row.semantic_cell_admitted
                                    for row in report.decisions) == 3)
check("E one proof cell", sum(row.proof_cell_admitted
                              for row in report.decisions) == 1)
check("E factor proof absent", not report.decisions[0].proof_cell_admitted)
check("E EML proof absent", not report.decisions[1].proof_cell_admitted)
check("E ETP proof absent", not report.decisions[2].proof_cell_admitted)
check("E macro state square absent", not report.decisions[3].state_square_present)
check("E macro proof admitted", report.decisions[3].proof_cell_admitted)
check("E missing witnesses named", all(
    row.proof_cell_admitted or row.missing_witness for row in report.decisions
))

section("F. Higher missing-filler controls")
check("F two controls", len(report.higher_controls) == 2)
check("F both boundaries closed", all(row.closed_boundary
                                      for row in report.higher_controls))
check("F no admitted filler", all(not row.admitted_higher_filler
                                  for row in report.higher_controls))
check("F no inferred filler", all(not row.inferred_higher_filler
                                  for row in report.higher_controls))
check("F reopening witnesses", all(row.reopening_witness
                                   for row in report.higher_controls))

section("G. Fresh cell reconstruction")
factor_squares = work.state_squares(
    factor.build_factor_diagram(identifier="work186/gate/factor"), sector="factor",
)
eml_squares = work.state_squares(
    emlstate.build_eml_fixture("expanded").diagram, sector="eml",
)
check("G square counts", (len(factor_squares), len(eml_squares)) == (24, 1))
check("G all squares verify", all(map(work.verify_state_square,
                                      factor_squares + eml_squares)))
cells = tuple(map(work.semantic_comparison_cell, factor_squares + eml_squares))
check("G all event words distinct", all(
    cell.boundary_words[0] != cell.boundary_words[1] for cell in cells
))
check("G semantic cells do not claim proof", all(not cell.proof_role_claimed
                                                 for cell in cells))

section("H. Boundary policy")
check("H literal-constructor rule", "literal proof constructor" in report.adapter_rule)
check("H semantic/proof not identified", report.semantic_equals_proof_claimed is False)
check("H no automatic filler", report.automatic_filler_factory_claimed is False)
check("H eight nonclaims", len(report.nonclaims) == 8)

section("I. Mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"I rejects {label}", rejected)
attack("I corrupt seal rejected", not work.verify_work186_semantic_proof_comparisons_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("J. Lineage and scope")
check("J rooted at Work 185", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("J exact Work-186 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("J Work report present", (ROOT / "work-186.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
