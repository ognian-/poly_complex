#!/usr/bin/env python3
"""Experiment 275: Work-260 graded Q/H/K and coefficient calculus."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp275 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import graded_qhk_coefficient_calculus as work  # noqa: E402


PARENT = "49e99ea"
SOURCE_HASH = "b7116ed589251a7e24057d320f2c4c473186da5ad104be7021380b214bf0a21b"
SCOPE = {
    "apoly/graded_qhk_coefficient_calculus.py",
    "experiments/exp275_graded_qhk_coefficient_calculus.py",
    "work-260.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check(); g, c, t = r.graded, r.coefficients, r.torsion
print("\nA. Graded Hom differential\n--------------------------")
check("source hash", sha("apoly/graded_qhk_coefficient_calculus.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK260_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work260_report(r))
check("nonzero-differential tetrahedron", g.base_ranks == (4, 6, 4, 1)
      and g.boundary_squared_zero)
check("Q/H/K parity", (g.q_formula, g.h_formula, g.k_formula)
      == ("delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd"))
check("two delta-squared checks", g.total_delta_squared_checks == 2
      and g.total_delta_squared_failures == 0
      and g.delta2_on_h_zero and g.delta2_on_k_zero)
check("wrong H parity rejected", g.wrong_h_parity_rejected
      and g.wrong_h_parity_residual_ranks == (0, 1, 1, 0))
check("wrong K parity rejected", g.wrong_k_parity_rejected
      and g.wrong_k_parity_residual_ranks == (0, 1, 0))

print("\nB. Rectangular coefficient naturality\n-------------------------------------")
check("three coefficient shapes", c.rectangular_shapes == ((3, 2), (1, 2), (1, 1)))
check("24 component squares", c.component_naturality_checks == 24
      and c.component_naturality_failures == 0)
check("12 differential lifts", c.delta_lift_checks == 12
      and c.delta_lift_failures == 0)
check("eight compositions", c.sequential_composition_checks == 8
      and c.sequential_composition_failures == 0)
check("nonreflection witness", c.projection_kernel_vector == (0, 1)
      and c.source_h2_obstruction_nonzero
      and c.projected_h2_obstruction_zero and not c.arbitrary_reflection)

print("\nC. Torsion-sensitive base change\n-------------------------------")
check("integral doubled obstruction", t.integer_attachment == 2
      and t.integer_h2_group == "Z/2")
check("mod two ranks", (t.mod2_d3_rank, t.mod2_h2_rank, t.mod2_h3_rank)
      == (0, 1, 1) and t.mod2_tor_signal)
check("mod three ranks", (t.mod3_d3_rank, t.mod3_h2_rank, t.mod3_h3_rank)
      == (1, 0, 0) and t.odd_characteristic_kills_class)
check("no generic derived theorem", not t.generic_derived_base_change_claimed)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work259", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
