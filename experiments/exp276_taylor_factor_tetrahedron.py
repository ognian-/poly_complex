#!/usr/bin/env python3
"""Experiment 276: Work-261 native Taylor factor tetrahedron."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp276 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import taylor_factor_tetrahedron as work  # noqa: E402


PARENT = "815030b"
SOURCE_HASH = "e472b84aef7f8a39f28fe8b06893e9070715366905a72f711e6ba9f5d144bd71"
SCOPE = {
    "apoly/taylor_factor_tetrahedron.py",
    "experiments/exp276_taylor_factor_tetrahedron.py",
    "work-261.md",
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


r = work.self_check(); p, w, s = r.primes, r.resolution, r.specialization
print("\nA. Coordinate-prime factor carrier\n----------------------------------")
check("source hash", sha("apoly/taylor_factor_tetrahedron.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK261_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work261_report(r))
check("polynomial ring and primes", p.ring == "Z[x0,x1,x2,x3]"
      and p.generators == ("x0", "x1", "x2", "x3")
      and p.primitive_linear_count == 4)
check("pairwise gcd one", p.pairwise_gcd_one_checks == 6
      and p.pairwise_gcd_one_failures == 0)
check("simplex cell counts", p.cell_counts_by_factor_degree == (4, 6, 4, 1))
check("fifteen lcm labels", p.lcm_label_checks == 15 and p.lcm_label_failures == 0)

print("\nB. Native weighted syzygies\n---------------------------")
check("augmented ranks", w.augmented_ranks == (1, 4, 6, 4, 1))
check("boundary shapes", w.boundary_shapes == ((1, 4), (4, 6), (6, 4), (4, 1)))
check("32 incidences", w.incidence_checks == 32 and w.incidence_failures == 0)
check("chain complex", w.square_zero_checks == 3 and w.square_zero_failures == 0)
check("native factor faces/volume", w.native_factor_faces and w.native_factor_volume)
check("prime-weighted volume", w.volume_boundary
      == ("-x3*f012", "+x2*f013", "-x1*f023", "+x0*f123"))
check("unweighted factor shell rejected", w.wrong_unweighted_residual_nonzero_count == 6
      and w.wrong_unweighted_volume_rejected)

print("\nC. Cellular specialization boundary\n-----------------------------------")
check("three specialization squares", s.comparison_checks == 3
      and s.comparison_failures == 0)
check("entire simplex incidence recovered", s.edge_complex_recovered
      and s.face_complex_recovered and s.volume_boundary_recovered)
check("nonzero polynomial killed", s.nonzero_polynomial == "x0 - x1"
      and s.polynomial_nonzero_before and s.specialized_value == 0)
check("wrong factor shell hidden", s.wrong_factor_boundary_becomes_cellular_cycle)
check("preservation not reflection", s.preserves_factor_boundary
      and not s.reflects_factor_boundary)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work260", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
