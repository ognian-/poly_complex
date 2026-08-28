#!/usr/bin/env python3
"""Experiment 280: Work-265 lazy tetrahedral coherence family."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp280 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import lazy_tetrahedral_coherence_family as work  # noqa: E402


PARENT = "56c8ba2"
SOURCE_HASH = "a88acb1e20defeffe0a95d0bdb2e463dc71b4c2cb1be5298b11634ad23681236"
SCOPE = {
    "apoly/lazy_tetrahedral_coherence_family.py",
    "experiments/exp280_lazy_tetrahedral_coherence_family.py",
    "work-265.md",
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


r = work.self_check(); full, law, o = r.full_observation, r.law, r.operations
print("\nA. Virtual tetrahedral carrier\n------------------------------")
check("source hash", sha("apoly/lazy_tetrahedral_coherence_family.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK265_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work265_report(r))
check("three source pins", len(r.source_pins) == 3 and r.source_pins_ok)
check("ambient trillion", r.ambient_size == work.N == 10**12)
check("four schemas", r.stored_schema_count == 4
      and tuple(x.multiplicity_per_index for x in r.schemas) == (4, 6, 4, 1))
check("fifteen trillion cells", r.virtual_cell_count == 15 * 10**12)
check("full region symbolic", full.region.intervals == ((0, 10**12),)
      and full.region.cardinality == 10**12)
check("Q/H/K retained", len(full.q_formulas) == 6 and len(full.h_formulas) == 4
      and full.k_formula == "K0123[i]=-t[i,0123]")

print("\nB. Universal local law\n----------------------")
check("six-four-one law", (law.edge_count, law.face_count, law.volume_count)
      == (6, 4, 1))
check("volume orientation", law.volume_boundary == (-1, 1, -1, 1))
check("H/K coordinates", law.h_coefficients == (-1, -1, -1, -1)
      and law.k_coefficient == -1)
check("boundary squared", law.boundary_squared_zero)
check("universally quantified", law.q_h_k_exact_for_every_index)

print("\nC. Closed finite observations\n-----------------------------")
check("expected windows", o.left_region == ((100, 140),)
      and o.right_region == ((120, 170),))
check("intersection", o.intersection_region == ((120, 140),)
      and o.intersection_size == 20)
check("union", o.union_region == ((100, 170),) and o.union_size == 70)
check("restriction and union exact", o.nested_restriction_exact
      and o.compatible_union_exact)
check("coefficient interchange", o.coefficient_restriction_interchange)
check("meaning/provenance retained", o.semantic_admission_retained
      and o.q_h_k_provenance_retained)
check("three conflicts rejected", o.orientation_conflict_rejected
      and o.coefficient_conflict_rejected and o.semantic_conflict_rejected)
check("zero ambient iterations", r.ambient_iterations == 0)
check("closure", r.restrictions_closed and r.intersections_closed
      and r.compatible_unions_closed)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work264", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
