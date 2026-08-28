#!/usr/bin/env python3
"""Experiment 237: Work-222 branch-coefficient correction gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp237 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import branch_coefficient_corrections as work  # noqa: E402


PARENT = "62042da"
SOURCE_HASH = "c6586d9a175facbcf7be61a0b3c752e2eeaa2f4a37be5e061f81e4d064400011"
SCOPE = {
    "apoly/branch_coefficient_corrections.py",
    "experiments/exp237_branch_coefficient_corrections.py",
    "work-222.md",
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


report = work.self_check(); local = report.local_coefficients
affine = report.affine_transport; boundary = report.boundary

section("A. Frozen coefficient lift")
check("A source hash", sha("apoly/branch_coefficient_corrections.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK222_IDENTIFIER)
check("A verifies", work.verify_work222_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(report.source_pins) == 4 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)

section("B. Two-sheet corrected square")
check("B deck involution", local.deck_matrix == ((0, 1), (1, 0))
      and local.deck_involution)
check("B correction rank doubles", local.base_correction_ranks == (1, 0, 0)
      and local.lifted_correction_ranks == (2, 0, 0))
check("B homotopy square", local.lifted_homotopy_square
      and local.lifted_corrected_cone_chain_map)
check("B simultaneous intertwiner", local.simultaneous_deck_intertwines_Q
      and local.simultaneous_intertwiner_residual_ranks == (0, 0, 0))
check("B deck composition", local.deck_square_strict and local.composite_homotopy_square
      and local.composite_correction_equals_Q_tensor_deck
      and local.composite_cone_map_is_literal_composition)
check("B one-sided rejected", not local.one_sided_action_intertwines_Q
      and local.one_sided_intertwiner_residual_ranks == (1, 0, 0))
check("B erasure kernel", local.erasure_equivariant and local.erasure_kernel_rank == 1)

section("C. Value, jet, and local constant")
check("C values", (affine.value_checks, affine.value_failures) == (16, 0))
check("C jets", (affine.jet_checks, affine.jet_failures) == (48, 0))
check("C involution", (affine.involution_checks, affine.involution_failures) == (16, 0))
check("C branch constants", (affine.positive_pi_i_constants,
      affine.negative_pi_i_constants) == (8, 8))
check("C derivative separation", affine.locally_constant_derivative_zero
      and not affine.first_jet_recovers_branch_constant)

section("D. Erasure and discriminant")
check("D erasure counts", (boundary.branch_aware_states,
      boundary.erased_base_states, boundary.erasure_collisions) == (16, 8, 8))
check("D bare square only", boundary.square_relation_survives_erasure
      and not boundary.EML_values_survive_erasure and not boundary.monodromy_survives_erasure)
check("D discriminant", boundary.algebraic_root_relation_defined
      and not boundary.root_cover_etale and not boundary.lifted_log_defined
      and not boundary.coefficient_transport_defined)
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D twelve attacks", ATTACK_PASS == 12)

section("E. Descent and exact scope")
check("E parent Work221", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E seven nonclaims", len(report.nonclaims) == 7)
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
