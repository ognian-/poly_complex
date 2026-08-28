#!/usr/bin/env python3
"""Experiment 235: Work-220 correction-composition/coherence gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp235 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import correction_composition_coherence as work  # noqa: E402


PARENT = "08a443f"
SOURCE_HASH = "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"
SCOPE = {
    "apoly/correction_composition_coherence.py",
    "experiments/exp235_correction_composition_coherence.py",
    "work-220.md",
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


report = work.self_check(); comp = report.composition
secondary = report.secondary; obstruction = report.obstruction

section("A. Frozen generic formulas")
check("A source hash", sha("apoly/correction_composition_coherence.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK220_IDENTIFIER)
check("A verifies", work.verify_work220_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A two pins", len(report.source_pins) == 2 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)
check("A correction formula", report.composition_formula == "Q_21=Q_2 R_1+S_2 Q_1")
check("A cone formula", report.cone_formula
      == "M(Q_2)M(Q_1)=M(Q_2 R_1+S_2 Q_1)")

section("B. Composition and associativity")
check("B step corrections", comp.step_corrections == (1, 2, 3))
check("B pair equation", comp.pair_homotopy_equation)
check("B pair cone composition", comp.pair_cone_composition_exact)
check("B triple equations", comp.triple_left_homotopy_equation
      and comp.triple_right_homotopy_equation)
check("B correction associative", comp.correction_associative
      and comp.triple_left_correction_entries == comp.triple_right_correction_entries)
check("B cone associative", comp.cone_composition_associative)
check("B typed order control", comp.typed_order_control_rejected
      and comp.wrong_order_boundary_ranks == (1, 1))

section("C. Secondary coherence")
check("C nonzero cycle", secondary.secondary_cycle_ranks == (1, 1, 0)
      and secondary.secondary_cycle_closed)
check("C direct correction", secondary.direct_correction_valid
      and secondary.direct_differs_from_composite)
check("C dH-Hd", secondary.difference_equals_dH_minus_Hd)
check("C cone block", secondary.forced_cone_secondary_block
      == "if Q_direct-Q_paste=dH-Hd, use cone homotopy [[0,-H],[0,0]]")
check("C cone homotopy", secondary.cone_homotopy_identity
      and secondary.cone_map_difference_ranks
      == secondary.cone_homotopy_boundary_ranks == (0, 1, 1, 0))

section("D. Exact secondary obstruction")
check("D cycle", obstruction.difference_is_cycle
      and obstruction.correction_difference_ranks == (1, 0))
check("D no degree two", obstruction.degree_two_unknown_count == 0)
check("D no filler", obstruction.secondary_boundary_rank == 0
      and not obstruction.secondary_filler_exists)
check("D reopening datum", bool(obstruction.reopening_datum))
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D twelve attacks", ATTACK_PASS == 12)

section("E. Descent and exact scope")
check("E parent Work219", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E five nonclaims", len(report.nonclaims) == 5)
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
