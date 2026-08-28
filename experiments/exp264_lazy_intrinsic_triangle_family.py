#!/usr/bin/env python3
"""Experiment 264: Work-249 lazy intrinsic triangle family."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp264 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import lazy_intrinsic_triangle_family as work  # noqa: E402


PARENT = "4e6a331"
SOURCE_HASH = "6051f925c56c6fe72020ce4296f43ed215958913822d2ce522315f48f0378cdf"
SCOPE = {
    "apoly/lazy_intrinsic_triangle_family.py",
    "experiments/exp264_lazy_intrinsic_triangle_family.py",
    "work-249.md",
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


r = work.self_check(); o, law = r.operations, r.local_law
print("\nA. Trillion-scale schema\n------------------------")
check("source hash", sha("apoly/lazy_intrinsic_triangle_family.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work249_report(r))
check("N=10^12", r.ambient_size == 10**12)
check("three stored schemas", r.stored_schema_count == 3
      and tuple(x.dimension for x in r.schemas) == (0, 1, 2))
check("seven trillion virtual cells", r.virtual_cell_count == 7 * 10**12)
check("full region symbolic", r.full_observation.region.intervals == ((0, 10**12),)
      and r.full_observation.region.cardinality == 10**12)
check("zero ambient materialization", r.ambient_indices_materialized == 0
      and not r.ambient_iteration_performed)
check("only three samples named", r.sample_count == 3
      and r.sample_indices == (0, 10, 10**12 - 1))

print("\nB. Q/H law and provenance\n-------------------------")
check("symbolic local law", law.direct_q == (0, 0, 1)
      and law.pasted_q == (1, 1, 0))
check("intrinsic H equation", law.direct_minus_pasted == law.d_h
      and law.h_coefficient == -1 and law.exact_for_every_symbolic_index)
check("Q formulas retained", len(r.full_observation.q_formulas) == 3)
check("H formula retained", r.full_observation.h_formula == "Hdirect[i]=-f[i,012]")
check("provenance retained", r.full_observation.provenance
      == ("Work245/oriented-face", "Work248/coefficient-law"))

print("\nC. Closed lazy operations\n-------------------------")
check("intersection", o.intersection_region == ((20, 30),)
      and o.intersection_size == 10)
check("union", o.union_region == ((10, 45),) and o.union_size == 35)
check("nested restriction", o.nested_restriction_exact)
check("compatible gluing", o.compatible_union_exact)
check("coefficient/restriction interchange", o.coefficient_restriction_interchange)
check("conflict rejected", o.conflict_rejected and "conflicting" in o.conflict_reason)
check("closure flags", r.restrictions_closed and r.intersections_closed
      and r.unions_closed_when_compatible)
check("bounded claim", not r.generic_sparse_descent_claimed)

print("\nD. Commit scope\n---------------")
check("parent Work248", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
