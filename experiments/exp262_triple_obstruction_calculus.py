#!/usr/bin/env python3
"""Experiment 262: Work-247 triple sign and obstruction calculus."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp262 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import triple_obstruction_calculus as work  # noqa: E402


PARENT = "6a2e727"
SOURCE_HASH = "32156f7aee8eb72e61bcaa403ee267db3b081ab1eaf62c24ae82bd19c96ab7a4"
SCOPE = {
    "apoly/triple_obstruction_calculus.py",
    "experiments/exp262_triple_obstruction_calculus.py",
    "work-247.md",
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


r = work.self_check(); missing, primitive, reversed_case, torsion, doubled = r.cases
print("\nA. Integral obstruction group\n-----------------------------")
check("source hash", sha("apoly/triple_obstruction_calculus.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work247_report(r))
check("cycle group rank one", r.edge_boundary_rank == 2
      and r.cycle_kernel_rank == 1 and r.primitive_cycle == (1, 1, -1))
check("missing face gives Z", missing.h1_free_rank == 1
      and missing.h1_torsion == () and not missing.filler_exists_over_z)
check("primitive face kills class", primitive.h1_free_rank == 0
      and primitive.h1_torsion == () and primitive.filler_coefficient == 1)
check("reversed face adjusts H", reversed_case.filler_coefficient == -1)
check("doubled attachment gives Z/2", torsion.h1_torsion == (2,)
      and torsion.obstruction_class_coordinate == 1
      and not torsion.filler_exists_over_z)
check("double cycle fills", doubled.h1_torsion == (2,)
      and doubled.filler_coefficient == 1)
check("absence differs from torsion", r.absent_filler_distinct_from_nontrivial_torsion)

print("\nB. Forced signs\n---------------")
s = r.sign
check("Cech convention", s.cech_delta_q == (1, 1, -1) and s.cech_h == 1)
check("direct convention", s.direct_minus_pasted == (-1, -1, 1)
      and s.direct_h == -1 and s.direct_h_forced_unique)
check("opposite sign residual", s.opposite_h_rejected
      and s.opposite_h_residual == (-2, -2, 2))
check("orientation may reverse coherently", s.reversed_cell_boundary == (-1, -1, 1)
      and s.adjusted_reversed_h == 1
      and s.reversed_orientation_with_adjusted_h_valid)

print("\nC. Eligibility and meaning\n--------------------------")
e, a = r.eligibility, r.admission
check("noncycle rejected first", e.candidate_chain == (1, 0, 0)
      and e.vertex_boundary == (-1, 1, 0) and not e.candidate_is_cycle)
check("formal filler exists", a.primitive_formal_filler_exists
      and a.anonymous_degree_two_generator_formally_fills)
check("semantic face separately admitted", a.supplied_oriented_face_admitted)
check("anonymous cell has no Stokes meaning", not a.anonymous_generator_has_stokes_meaning)
check("endpoint equality has no proof meaning", not a.endpoint_equality_has_proof_meaning)
check("formal/semantic not identified", not a.formal_and_semantic_fillability_identified)
check("bounded claim", not r.generic_obstruction_theory_claimed)

print("\nD. Commit scope\n---------------")
check("parent Work246", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
