#!/usr/bin/env python3
"""Experiment 239: Work-224 ETP correction-cell gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp239 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import etp_correction_cells as work  # noqa: E402


PARENT = "1a18785"
SOURCE_HASH = "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"
SCOPE = {
    "apoly/etp_correction_cells.py",
    "experiments/exp239_etp_correction_cells.py",
    "work-224.md",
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


report = work.self_check(); eml = report.eml_cell
pasting = report.pasting; secondary = report.secondary; census = report.relative_census

section("A. Frozen proof boundary")
check("A source hash", sha("apoly/etp_correction_cells.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK224_IDENTIFIER)
check("A verifies", work.verify_work224_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A five pins", len(report.source_pins) == 5 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)

section("B. Declared EML Q cell")
check("B literal cell", work._cell_verifies(eml))
check("B adapter", eml.signature_adapter == "dg-chain-homotopy-boundary/v1")
check("B routes", eml.left_route.steps == ("R", "G")
      and eml.right_route.steps == ("F", "S"))
check("B orientation", eml.boundary_orientation == (-1, 1))
check("B Q rank", eml.correction_rank_profile == (1, 0, 0))
check("B supplied not inferred", not eml.inferred_from_parallel_objects
      and not eml.endpoint_factory)

section("C. Pasting constructor")
check("C children", pasting.first_cell_valid and pasting.second_cell_valid
      and pasting.composite_children_exact)
check("C composite cell", pasting.composite_cell_valid)
check("C Q formula", pasting.formula == "Q_21=Q_2 R_1+S_2 Q_1"
      and pasting.composite_Q_formula_exact)
check("C cone formula", pasting.composite_cone_formula_exact)
check("C associativity", pasting.associative_on_three_cells)

section("D. Secondary cell and holes")
check("D declared H cell", secondary.cell.role == "rewrite:3"
      and secondary.cell.boundary_orientation == (-1, 1))
check("D direct differs", secondary.cell.direct_and_pasted_distinct)
check("D dH-Hd", secondary.cell.boundary_equals_dH_minus_Hd)
check("D cone homotopy", secondary.cell.induced_cone_homotopy_exact)
check("D obstructed cycle", secondary.obstructed_cycle_closed
      and secondary.obstructed_degree_two_unknowns == 0
      and not secondary.obstructed_filler_exists)
check("D admissions", tuple(row.proof_cell_admitted for row in report.admissions)
      == (True, False, False))
check("D relative cokernel", census.matrix_rank_over_Z == 2
      and census.cokernel_free_rank == 2 and not census.cokernel_torsion)
check("D secondary filled", census.secondary_matrix_rank == 1
      and census.secondary_cokernel_free_rank == 0)
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D fourteen attacks", ATTACK_PASS == 14)

section("E. Descent and exact scope")
check("E parent Work223", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E counts", (report.declared_two_cell_count,
      report.declared_pasting_constructor_count, report.declared_three_cell_count,
      report.exact_unfilled_boundary_count) == (2, 1, 1, 2))
check("E seven nonclaims", len(report.nonclaims) == 7)
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
