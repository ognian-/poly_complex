#!/usr/bin/env python3
"""Experiment 233: Work-218 homotopy-corrected-cone gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp233 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import homotopy_corrected_cone as work  # noqa: E402


PARENT = "2dccffb"
SOURCE_HASH = "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"
SCOPE = {
    "apoly/homotopy_corrected_cone.py",
    "experiments/exp233_homotopy_corrected_cone.py",
    "work-218.md",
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
positive = report.positive_fixture

section("A. Generic corrected constructor")
check("A source hash", sha("apoly/homotopy_corrected_cone.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK218_IDENTIFIER)
check("A verifies", work.verify_work218_report(report))
check("A frozen digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A finite free Z", report.generic_over_finite_free_Z)
check("A Q supplied", report.constructor_requires_supplied_Q)
check("A vertical witness separate", report.equivalence_requires_vertical_witness)

section("B. Forced sign and positive witness")
check("B cone convention", report.sign_derivation.cone_differential
      == "d_Cone=[[d_A,F],[0,-d_C]] on A_n plus C_(n-1)")
check("B forced minus sign", report.sign_derivation.forced_block
      == "X=-Q, hence M=[[S,-Q],[0,R]]")
check("B defect ranks", positive.defect_ranks == (1, 1))
check("B correction ranks", positive.correction_ranks == (1, 0))
check("B corrected residual zero", positive.corrected_residual_ranks == (0, 0))
check("B chain map", positive.corrected_chain_map)
check("B degreewise isomorphism", positive.corrected_degreewise_isomorphism)
check("B inverse", positive.inverse_checks == 6 and positive.inverse_failures == 0)

section("C. Exact obstruction and separation")
check("C non-nullhomotopic", not report.nonnull_obstruction.nullhomotopy_exists)
check("C H0 obstruction", report.nonnull_obstruction.defect_ranks == (1,)
      and report.nonnull_obstruction.boundary_image_ranks == (0,))
check("C strict specialization", report.controls.strict_q_zero_recovers_block_diagonal
      and report.controls.strict_comparison_chain_map)
check("C weak corrected chain map",
      report.controls.corrected_without_vertical_equivalence_chain_map)
check("C weak not isomorphism",
      not report.controls.corrected_without_vertical_equivalence_isomorphism)
check("C chain/equivalence separated", report.controls.chain_map_not_equivalence_separated)

section("D. Focused attacks")
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D nine attacks", ATTACK_PASS == 9)
check("D five nonclaims", len(report.nonclaims) == 5)
check("D report has no hidden failures", report.attack_failures == 0)

section("E. Descent and exact scope")
check("E parent Work217", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E controls digest", report.controls.digest
      and all(value is not None for value in asdict(report.controls).values()))
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
