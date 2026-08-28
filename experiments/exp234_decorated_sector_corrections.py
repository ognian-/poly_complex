#!/usr/bin/env python3
"""Experiment 234: Work-219 independent-sector correction gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp234 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import decorated_sector_corrections as work  # noqa: E402


PARENT = "3d927f7"
SOURCE_HASH = "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de"
SCOPE = {
    "apoly/decorated_sector_corrections.py",
    "experiments/exp234_decorated_sector_corrections.py",
    "work-219.md",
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


report = work.self_check(); factor = report.factor; eml = report.eml

section("A. Independent frozen evidence")
check("A source hash", sha("apoly/decorated_sector_corrections.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK219_IDENTIFIER)
check("A verifies", work.verify_work219_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(report.source_pins) == 4 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)
source = (ROOT / "apoly/decorated_sector_corrections.py").read_text()
check("A no predecessor imports", "from . import factor_resolution" not in source
      and "from . import eml_resolution" not in source)

section("B. Actual factor correction")
check("B defect ranks", factor.defect_ranks == (1, 1))
check("B exact Q", factor.correction_entries[0]
      == ((-1, -1, -1, 0), (0, 0, 0, 0)))
check("B unique system", factor.correction_system_rank
      == factor.correction_unknowns == 8)
check("B integral", factor.integral_solution and factor.homotopy_equation_holds)
check("B corrected chain map", factor.corrected_cone_chain_map
      and factor.corrected_cone_residual_ranks == (0, 0))
check("B quasi-isomorphism", factor.source_cone_acyclic
      and factor.target_cone_acyclic and factor.corrected_cone_quasi_isomorphism)
check("B not degreewise isomorphism", not factor.corrected_cone_degreewise_isomorphism)

section("C. Actual EML correction")
check("C defect ranks", eml.defect_ranks == (1, 1, 0))
check("C exact Q", eml.correction_entries[0]
      == ((0, 0, -1, 0, 0), (0, 0, 0, 0, 0)))
check("C unique system", eml.correction_system_rank == eml.correction_unknowns == 10)
check("C integral", eml.integral_solution and eml.homotopy_equation_holds)
check("C corrected chain map", eml.corrected_cone_chain_map
      and eml.corrected_cone_residual_ranks == (0, 0, 0))
check("C cone isomorphism", eml.corrected_cone_degreewise_isomorphism)
check("C guard retained", "u>0" in eml.decoration_guard)

section("D. Cross-sector restraint and attacks")
check("D two independent sectors", report.independent_sector_count == 2)
check("D summary counts", (report.integral_correction_count,
      report.corrected_chain_map_count, report.correction_unique_count,
      report.cone_quasi_isomorphism_count,
      report.degreewise_cone_isomorphism_count) == (2, 2, 2, 2, 1))
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D twelve attacks", ATTACK_PASS == 12)
check("D six nonclaims", len(report.nonclaims) == 6)

section("E. Descent and exact scope")
check("E parent Work218", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
