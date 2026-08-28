#!/usr/bin/env python3
"""Experiment 282: Work-267 scheduling, rewrite cube, and extraction."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp282 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import tetrahedral_schedule_rewrite_extraction as work  # noqa: E402


PARENT = "232b0bb"
SOURCE_HASH = "fa49dba321214d95eec6285fae9e5da02aaa09d0f39186180b274b2dabf1e516"
SCOPE = {
    "apoly/tetrahedral_schedule_rewrite_extraction.py",
    "experiments/exp282_tetrahedral_schedule_rewrite_extraction.py",
    "work-267.md",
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


r = work.self_check(); s, red, cube, ext = r.schedule, r.reduction, r.rewrite_cube, r.extraction
print("\nA. Symbolic scheduling\n----------------------")
check("source hash", sha("apoly/tetrahedral_schedule_rewrite_extraction.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK267_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work267_report(r))
check("three source pins", len(r.source_pins) == 3 and r.source_pins_ok)
check("trillion-point family", s.point_count == 10**12
      and s.virtual_phase_instances == 4 * 10**12 and s.ambient_points_iterated == 0)
check("interchange involution", s.interchange_determinant == -1
      and s.interchange_inverse_exact)
check("dependence legality", s.spatial_interchange_preserves_dependence
      and not s.phase_reversal_preserves_dependence and s.legal_schedule_count == 2)
check("phase grading retained", s.local_phase_order == ("presentation", "Q", "H", "K"))

print("\nB. Reduction and rewrite coherence\n----------------------------------")
check("integer reassociation", red.left_coefficient_vector
      == red.right_coefficient_vector == (1, -1, 1, -1)
      and red.exact_integer_reassociation)
check("floating guard", not red.floating_reassociation_authorized
      and not red.floating_error_certificate_present)
check("three pair checks", cube.pairwise_commutation_checks == 3
      and cube.pairwise_commutation_failures == 0)
check("six orders one endpoint", cube.ordering_count == 6
      and cube.unique_semantic_endpoints == 1)
check("one cubical certificate", (cube.cubical_vertex_count, cube.cubical_edge_count,
      cube.cubical_face_count, cube.cubical_volume_count) == (8, 12, 6, 1)
      and cube.one_parametric_cube_certificate)
check("provenance retained", cube.q_h_k_provenance_retained)
check("orientation remains typed", not cube.orientation_flip_commutes_without_k_adapter)
check("comparison restraint", not cube.equality_saturation_beaten_claimed)

print("\nC. Typed extraction\n-------------------")
check("five projections", len(ext.candidates) == 5
      and all(row.ambient_iterations == 0 for row in ext.candidates))
check("endpoint cost divergence", ext.endpoint_outcome.compact_winner
      == "collapsed-endpoint" and ext.endpoint_outcome.diagnostic_winner == "admitted-k")
check("face filter", ext.face_outcome.eligible == ("h-shell", "formal-k", "admitted-k"))
check("formal K filter", ext.formal_k_outcome.eligible == ("formal-k", "admitted-k"))
check("admitted K filter", ext.admitted_k_outcome.eligible == ("admitted-k",))
check("cheap incoherent rejected", ext.cheapest_incoherent_rejected_for_admitted_k)
check("cost is declared, not canonical", not ext.cost_winner_canonical
      and not ext.hardware_performance_measured)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work266", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
