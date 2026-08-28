#!/usr/bin/env python3
"""Experiment 212: Work-197 native/ETP proof-lift release gate."""

from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp212 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import native_etp_proof_lift as work  # noqa: E402

PARENT_COMMIT = "72192e8f1addf736f235ac49571388062e25f316"
EXPECTED_SOURCE_HASH = "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"
EXPECTED_SCOPE = {"apoly/native_etp_proof_lift.py",
                  "experiments/exp212_native_etp_proof_lift.py", "work-197.md"}
PASS = FAIL = ATTACK_PASS = 0


def section(title):
    print("\n" + title + "\n" + "-" * len(title))


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def attack(label, condition):
    global ATTACK_PASS
    check(label, condition); ATTACK_PASS += condition is True


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.build_work197_native_etp_proof_lift_report()
section("A. Frozen proof cut")
actual = hashlib.sha256((ROOT / "apoly/native_etp_proof_lift.py").read_bytes()).hexdigest()
check("A source hash", actual == EXPECTED_SOURCE_HASH, actual)
check("A identifier", report.identifier == work.WORK197_IDENTIFIER)
check("A report verifies", work.verify_work197_native_etp_proof_lift_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(report.source_pins) == 4)
for path, expected in report.source_pins:
    check("A pin " + path, hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected)

section("B. Narrow Work-126 inventory")
inventory = report.proof_inventory
check("B source identity", inventory.work126_report_identifier
      == "work126/proof-relevant-selected-panel/v1")
check("B exact counts", (inventory.named_path_count, inventory.parallel_family_count,
      inventory.declared_cell_count) == (22, 2, 1))
check("B no endpoint factory", not inventory.endpoint_cell_factory_exists)
check("B macro cell verifies", inventory.macro_cell_verifies)
check("B Peiffer lengths", inventory.peiffer_path_lengths == (4, 4))
check("B Peiffer traces", inventory.peiffer_address_traces == (
    ("root", "left", "right", "root"),
    ("root", "right", "left", "root")))
check("B paths distinct", inventory.peiffer_paths_distinct)
check("B no Peiffer constructor", inventory.peiffer_constructor_match_count == 0)

section("C. Native square structural adapter")
adapter = report.independence_adapter
check("C square 31", adapter.native_cell_id == 31)
check("C native paths", (adapter.native_left_edges, adapter.native_right_edges)
      == ((42, 45), (43, 25)))
check("C native roles", (adapter.native_left_rule_roles, adapter.native_right_rule_roles)
      == (("mul-one", "mul-zero"), ("mul-zero", "mul-one")))
check("C ETP core order", (adapter.etp_left_addresses, adapter.etp_right_addresses)
      == (("left", "right"), ("right", "left")))
check("C route and occurrence match", adapter.route_shape_matches
      and adapter.occurrence_order_matches and adapter.source_target_incidence_retained)
check("C signature does not", not adapter.algebraic_signature_preserved)
check("C no exact proof adapter", not adapter.exact_etp_boundary_adapter)

section("D. Four proof-lift ranks")
macro, peiffer, square, triangle = report.boundaries
check("D macro filled", macro.proof_paths_literal and macro.exact_proof_boundary_adapter_present
      and macro.constructor_boundary_matches and macro.proof_cell_admitted)
check("D macro grade zero", macro.obstruction_grade == 0 and not macro.missing_witnesses)
check("D Peiffer exact boundary", peiffer.proof_paths_literal
      and peiffer.exact_proof_boundary_adapter_present)
check("D Peiffer unfilled", not peiffer.proof_cell_admitted
      and peiffer.proof_constructor_identifier is None and peiffer.obstruction_grade == 1)
check("D square structural only", square.structural_adapter_present
      and not square.algebraic_signature_adapter_present
      and not square.exact_proof_boundary_adapter_present
      and not square.proof_cell_admitted and square.obstruction_grade == 2)
check("D triangle shape obstruction", not triangle.structural_adapter_present
      and not triangle.exact_proof_boundary_adapter_present
      and not triangle.proof_cell_admitted and triangle.obstruction_grade == 3)
check("D all semantically equal", all(row.semantic_equality_witnessed for row in report.boundaries))
check("D exactly one proof cell", sum(row.proof_cell_admitted for row in report.boundaries) == 1)

section("E. Relative proof-defect module")
obstruction = report.obstruction
check("E 4-by-1 incidence", obstruction.filler_to_boundary_matrix
      == ((1,), (0,), (0,), (0,)))
check("E Smith rank one", obstruction.matrix_rank_over_z == 1
      and obstruction.smith_diagonal == (1,))
check("E cokernel Z3", obstruction.cokernel_free_rank == 3
      and obstruction.cokernel_torsion == ())
check("E distinct relative classes", (obstruction.peiffer_relative_class,
      obstruction.native_square_relative_class, obstruction.native_triangle_relative_class)
      == ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
check("E patch top chain", obstruction.native_patch_top_chain == (0, 0, -1, 1))
check("E patch class nonzero", obstruction.native_patch_relative_class == (0, -1, 1)
      and obstruction.native_patch_class_nonzero)
check("E bounded only", not obstruction.relative_module_is_universal_proof_obstruction)

section("F. Filler discipline and attacks")
check("F two controls", len(report.higher_controls) == 2)
check("F no higher constructors", all(not row.supplied_higher_constructor
                                       for row in report.higher_controls))
check("F no inferred fillers", all(not row.inferred_higher_filler
                                    for row in report.higher_controls))
check("F adapter rule exact", "literal proof constructor" in report.adapter_rule
      and "signature-preserving" in report.adapter_rule)
for label, rejected in work.focused_attacks(report):
    attack("F rejects " + label, rejected)

section("G. Lineage and scope")
check("G descends from Work 196", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT_COMMIT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("G exact scope", changed == EXPECTED_SCOPE, sorted(changed ^ EXPECTED_SCOPE))
check("G report", (ROOT / "work-197.md").is_file())
check("G predecessors immutable", not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("G attacks", ATTACK_PASS == 11)
check("G no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
