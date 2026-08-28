#!/usr/bin/env python3
"""Experiment 238: Work-223 COPY-conormal correction gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp238 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import copy_conormal_correction_transport as work  # noqa: E402


PARENT = "67148af"
SOURCE_HASH = "81f2ee7dc4f2964c46a7c5ab39d53ca12136d591b9141bb6be377078e50d037d"
SCOPE = {
    "apoly/copy_conormal_correction_transport.py",
    "experiments/exp238_copy_conormal_correction_transport.py",
    "work-223.md",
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


report = work.self_check(); conormal = report.conormal
transport = report.transport; normal = report.normal_response

section("A. Frozen conormal refinement")
check("A source hash", sha("apoly/copy_conormal_correction_transport.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK223_IDENTIFIER)
check("A verifies", work.verify_work223_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(report.source_pins) == 4 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)

section("B. Rank-one to rank-two COPY normals")
check("B coordinate prime", conormal.coordinate_change_determinant == 1
      and conormal.refined_ideal_is_coordinate_prime)
check("B ranks", (conormal.coarse_conormal_rank,
      conormal.refined_conormal_rank) == (1, 2))
check("B diagonal inclusion", conormal.inclusion_matrix == ((1,), (1,))
      and conormal.inclusion_swap_invariant)
check("B two retracts", conormal.left_retract_identity and conormal.right_retract_identity
      and conormal.swap_exchanges_collapses)
check("B no invariant integral retract", not conormal.swap_invariant_integral_retraction_exists
      and conormal.rational_symmetric_retraction == ("1/2", "1/2"))

section("C. Corrected factor transport")
check("C base ranks", transport.base_defect_ranks == (1, 1)
      and transport.base_correction_ranks == (1, 0))
check("C refined ranks", transport.refined_defect_ranks == (1, 1)
      and transport.refined_correction_ranks == (1, 0))
check("C hidden internal normal", (transport.transported_conormal_submodule_rank,
      transport.ambient_refined_conormal_rank,
      transport.unresolved_internal_normal_rank) == (1, 2, 1))
check("C corrected square", transport.refined_homotopy_square
      and transport.refined_corrected_cone_chain_map)
check("C two strict collapses", transport.left_collapse_strict
      and transport.right_collapse_strict)
check("C both recover base", transport.left_composite_is_base_square
      and transport.right_composite_is_base_square
      and transport.left_composite_correction_is_base_Q
      and transport.right_composite_correction_is_base_Q)
check("C cone compositions", transport.left_cone_composition_exact
      and transport.right_cone_composition_exact)
check("C symmetric sum rejected", not transport.symmetric_sum_is_retraction
      and transport.symmetric_sum_composite_scaling == 2)

section("D. Polynomial response and falsifiers")
check("D delta split", normal.coarse_delta_identity == "delta=delta_1+delta_2")
check("D normal coefficients", normal.refined_left_coefficients == ("z", "z")
      and normal.refined_right_coefficients == ("-y", "-y"))
check("D exact first order", normal.coordinate_identity_failures == 0
      and normal.second_normal_derivatives_zero)
check("D collisions retained", (normal.mod3_collision_coefficient,
      normal.mod3_mod5_collision_coefficient) == (7, 31)
      and normal.collision_congruence_failures == 0)
check("D incomplete observer", normal.collision_factor_signatures_differ
      and not normal.finite_observers_factorization_complete)
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D thirteen attacks", ATTACK_PASS == 13)

section("E. Descent and exact scope")
check("E parent Work222", subprocess.run(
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
