#!/usr/bin/env python3
"""Experiment 273: Work-258 oriented tetrahedral coherence."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp273 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import oriented_tetrahedral_coherence as work  # noqa: E402


PARENT = "81e1a5b"
SOURCE_HASH = "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d"
SCOPE = {
    "apoly/oriented_tetrahedral_coherence.py",
    "experiments/exp273_oriented_tetrahedral_coherence.py",
    "work-258.md",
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


r = work.self_check(); c, t, s = r.chains, r.tertiary, r.stokes
print("\nA. Integral tetrahedral chains\n------------------------------")
check("source hash", sha("apoly/oriented_tetrahedral_coherence.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK258_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work258_report(r))
check("ranks", c.ranks == (4, 6, 4, 1)
      and (c.d1_rank, c.d2_rank, c.d3_rank) == (3, 3, 1))
check("boundary squared", c.d1_d2_zero and c.d2_d3_zero)
check("six endpoints", c.endpoint_checks == 6 and c.endpoint_failures == 0)
check("four face boundaries", c.face_boundary_checks == 4
      and c.face_boundary_failures == 0)
check("full simplex contractible", c.full_homology_ranks == (1, 0, 0, 0))

print("\nB. Native H and K\n-----------------")
check("four native H faces", len(r.faces) == 4
      and all(x.exact and x.native_face for x in r.faces))
check("oriented shell", t.shell_coordinate == (-1, 1, -1, 1))
check("K=-volume", t.k_coordinate == -1 and t.k_nonzero and t.native_volume)
check("tertiary equation", t.h_shell_coordinate == t.d_k == (1, -1, 1, -1)
      and t.exact)
check("wrong sign rejected", t.wrong_k_coordinate == 1
      and t.wrong_sign_residual == (2, -2, 2, -2)
      and t.wrong_sign_rejected)

print("\nC. Absence, Stokes, and meaning\n------------------------------")
check("shell H2 rank one", c.shell_h2_rank == 1)
check("missing volume visible", t.missing_volume_shell_cycle
      and not t.missing_volume_has_filler)
check("3D Stokes", s.boundary_evaluation == s.coboundary_evaluation == -4
      and s.stokes_exact)
check("orientation/admission retained", s.orientation_retained and s.volume_admitted)
check("formal volume not semantic", not s.formal_volume_implies_semantic_meaning)
check("four dimensions typed", tuple(x[0] for x in s.object_per_dimension)
      == (0, 1, 2, 3))
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work257", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
