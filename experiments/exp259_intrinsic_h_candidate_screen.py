#!/usr/bin/env python3
"""Experiment 259: Work-244 intrinsic-H candidate screen."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp259 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import intrinsic_h_candidate_screen as work  # noqa: E402


PARENT = "5cbf029"
SOURCE_HASH = "b7d5d6d8c62d4d1a3ad0779e300e218ec73e01c04f609a04c37cd8dbea43b856"
SCOPE = {
    "apoly/intrinsic_h_candidate_screen.py",
    "experiments/exp259_intrinsic_h_candidate_screen.py",
    "work-244.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check(); o, t, p = r.oriented, r.tensor, r.proof
print("\nA. Oriented cellular candidate\n------------------------------")
check("source hash", sha("apoly/intrinsic_h_candidate_screen.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work244_report(r))
check("triangle ranks", o.ranks == (3, 3, 1))
check("boundary squared zero", o.boundary_squared_zero)
check("pasted correction", o.pasted_q == (1, 1, 0))
check("direct minus pasted", o.direct_minus_pasted == (-1, -1, 1))
check("intrinsic face equation", o.d_h == o.direct_minus_pasted
      and o.face_h == (-1,))
check("nonzero H", o.h_nonzero and o.h_intrinsic)
check("wrong orientation rejected", o.wrong_orientation_rejected
      and o.wrong_orientation_residual == (-2, -2, 2))
check("missing face leaves class", o.missing_face_obstruction_nonzero)

print("\nB. Orthogonal controls\n----------------------")
check("tensor is strictly equal", t.strict_associativity_exact
      and t.left_parenthesization == t.right_parenthesization == 30)
check("tensor cheap fixture has no nonzero H", not t.nonzero_intrinsic_h
      and t.available_degree_two_generators == 0)
check("tensor reopening retained", "dg tensor" in t.reopening_datum)
check("proof constructor intrinsic", p.proof_cell_admitted
      and p.proof_h_nonzero and p.proof_h_intrinsic)
check("proof lacks triple shape", not p.edge_factorization_supplied
      and not p.exact_triple_secondary_equation)
check("endpoint equality insufficient", p.endpoint_only_control_rejected)

print("\nC. Reversible selection\n-----------------------")
check("scores 6/3/4", tuple(row.score for row in r.scores) == (6, 3, 4))
check("unique cellular winner", r.unique_winner
      and r.selected_identifier == "oriented-cellular-stokes")
check("nothing frozen impossible", not r.failed_candidates_frozen_as_impossible
      and all(not row.permanently_rejected for row in r.scores))

print("\nD. Commit scope\n---------------")
check("parent Work243", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
