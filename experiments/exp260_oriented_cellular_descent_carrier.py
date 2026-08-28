#!/usr/bin/env python3
"""Experiment 260: Work-245 oriented cellular descent carrier."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp260 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import oriented_cellular_descent_carrier as work  # noqa: E402


PARENT = "e453979"
SOURCE_HASH = "fb7adfb6290b7be4336feb9a009190079512e246cf79784eb51ecc6a4b0413fe"
SCOPE = {
    "apoly/oriented_cellular_descent_carrier.py",
    "experiments/exp260_oriented_cellular_descent_carrier.py",
    "work-245.md",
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


r = work.self_check(); s, a = r.secondary, r.admission
print("\nA. Typed cellular carrier\n-------------------------")
check("source hash", sha("apoly/oriented_cellular_descent_carrier.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work245_report(r))
check("point and triangle ranks", r.point_ranks == (1, 0, 0)
      and r.carrier_ranks == (3, 3, 1))
check("cellular chain", r.carrier_chain_valid)
check("three edge squares", len(r.transitions) == 3
      and all(row.homotopy_square_valid for row in r.transitions))
check("three corrected cone maps", all(row.corrected_cone_map_valid
      for row in r.transitions))

print("\nB. Intrinsic secondary cell\n---------------------------")
check("pasted/direct Q", s.pasted_q0 == (1, 1, 0)
      and s.direct_q0 == (0, 0, 1))
check("direct minus pasted", s.direct_minus_pasted_q0 == (-1, -1, 1))
check("face H boundary", s.face_h0 == -1 and s.d_h0 == (-1, -1, 1))
check("secondary equation", s.exact_secondary_equation and s.secondary_cycle_closed)
check("cone homotopy", s.cone_maps_homotopic and s.cone_homotopy_nonzero)
check("wrong face sign rejected", s.wrong_face_sign_rejected
      and s.wrong_face_sign_residual == (-2, -2, 2))
check("intrinsic carrier origin", r.intrinsic_h_from_actual_face)

print("\nC. Admission and Stokes\n-----------------------")
check("supplied oriented face", a.supplied_face
      and a.oriented_incidence == (1, 1, -1))
check("literal discrete Stokes", a.discrete_stokes_exact
      and a.integral_over_boundary == a.coboundary_on_face == -3)
check("cellular meaning admitted", a.cellular_stokes_admitted)
check("other meanings not inferred", not a.proof_meaning_inferred
      and not a.history_meaning_inferred and not a.branch_meaning_inferred)
check("missing face not admitted", not a.missing_face_admitted)
check("object-per-dimension bounded", r.object_per_dimension_local_reading
      == ("presentations at vertices", "corrections on edges", "comparisons on faces")
      and not r.generic_object_per_dimension_claimed)

print("\nD. Commit scope\n---------------")
check("parent Work244", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
