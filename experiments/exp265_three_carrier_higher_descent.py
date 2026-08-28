#!/usr/bin/env python3
"""Experiment 265: Work-250 three-carrier higher descent."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp265 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import three_carrier_higher_descent as work  # noqa: E402


PARENT = "1954be1"
SOURCE_HASH = "d28bc5d1e8fc0e7ee40bf4c46cae1167104f18d00b246472914ab50bf5e8bdfe"
SCOPE = {
    "apoly/three_carrier_higher_descent.py",
    "experiments/exp265_three_carrier_higher_descent.py",
    "work-250.md",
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


r = work.self_check(); cr = r.cellular_recurrence
print("\nA. New carrier reaches the common operation\n-------------------------------------------")
check("source hash", sha("apoly/three_carrier_higher_descent.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work250_report(r))
check("trusted source pins", r.source_pins_ok and len(r.source_pins) == 6)
check("legacy identity only", len(r.legacy_report_pins) == 3
      and not r.controls.legacy_builders_imported
      and not r.controls.legacy_reports_replayed)
check("cellular corrected squares", cr.child_squares_exact
      and cr.pasted_square_exact and cr.direct_square_exact)
check("cellular correction recurrence", cr.correction_paste_formula_exact
      and cr.direct_minus_paste_is_d_h)
check("cellular fiber maps", cr.child_fiber_maps_exact
      and cr.pasted_fiber_map_exact and cr.direct_fiber_map_exact)
check("fiber composition and H", cr.fiber_maps_compose_strictly
      and cr.direct_paste_fiber_homotopy_exact)
check("coefficients and laziness", cr.coefficient_h_exact
      and cr.lazy_closed_exact and cr.ambient_iterations == 0)

print("\nB. Three-way comparison\n-----------------------")
check("three independent profiles", tuple(x.identifier for x in r.carriers)
      == ("factor", "eml", "cellular") and r.carrier_count == 3)
check("all carry nonzero H", all(x.h_nonzero for x in r.carriers))
check("all rectangular and lazy", all(x.rectangular_coefficients
      and x.lazy_closed_observations and x.lazy_ambient_size == 10**12
      for x in r.carriers))
check("only cellular H native", tuple(x.h_from_native_carrier_cell for x in r.carriers)
      == (False, False, True) and r.intrinsic_native_h_count == 1)
check("only cellular triple proved", tuple(x.genuine_triple_overlap for x in r.carriers)
      == (False, False, True) and r.genuine_triple_count == 1)
check("nine shared operations", r.shared.operation_count == 9
      and r.shared.all_three_realize_signature)
check("origins remain distinct", not r.shared.semantic_origin_common)
check("admissions remain distinct", len({x.semantic_admissions for x in r.carriers}) == 3)
check("failures retained", all(x.retained_failure for x in r.carriers))

print("\nC. Anti-ontology controls\n-------------------------")
c = r.controls
check("carriers not identified", not c.carriers_semantically_identified)
check("no native H invented", not c.native_h_inferred_for_factor
      and not c.native_h_inferred_for_eml)
check("no generic triple descent", not c.generic_triple_descent_claimed)
check("no object-per-dimension freeze", not c.object_per_dimension_frozen)
check("losing mechanisms retained", not c.losing_mechanisms_erased)

print("\nD. Commit scope\n---------------")
check("parent Work249", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
