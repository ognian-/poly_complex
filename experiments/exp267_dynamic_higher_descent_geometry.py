#!/usr/bin/env python3
"""Experiment 267: Work-252 dynamic higher-descent geometry."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp267 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import dynamic_higher_descent_geometry as work  # noqa: E402


PARENT = "ccee5bd"
SOURCE_HASH = "13d4af3bc56c562b3471fdcb6edf906da44080448d4e44c9f8c748c8256da096"
SCOPE = {
    "apoly/dynamic_higher_descent_geometry.py",
    "experiments/exp267_dynamic_higher_descent_geometry.py",
    "work-252.md",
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


r = work.self_check(); paste, cycle, filled, collapsed = r.stages
print("\nA. Dynamic trajectory\n---------------------")
check("source hash", sha("apoly/dynamic_higher_descent_geometry.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work252_report(r))
check("declared right triangle", r.embedding == ((0, 0), (1, 0), (1, 1)))
check("paste route", paste.cell_counts == (3, 2, 0)
      and paste.selected_route_unit_length == 2
      and paste.squared_route_distortion == (2, 1)
      and paste.angle_degrees == (90,))
check("shortcut creates cycle", cycle.cell_counts == (3, 3, 0)
      and cycle.h1_free_rank == 1 and cycle.squared_route_distortion == (1, 2))
check("turning curvature proxy", cycle.boundary_turning_degrees == (135, 90, 135)
      and cycle.boundary_turning_sum == 360)
check("face kills cycle", filled.cell_counts == (3, 3, 1)
      and filled.h1_free_rank == 0 and filled.filled_area_twice == 1)
check("collapse preserves homology", collapsed.cell_counts == (3, 2, 0)
      and collapsed.h1_free_rank == 0
      and r.transitions[2].homotopy_type_preserved)

print("\nB. What changes and what does not\n--------------------------------")
check("direct edge geometry/topology", r.transitions[0].delta_h1 == 1
      and r.transitions[0].one_skeleton_metric_changed)
check("fill invisible to one-skeleton metric", r.transitions[1].delta_h1 == -1
      and not r.transitions[1].one_skeleton_metric_changed)
check("collapse changes metric not homology", r.transitions[2].delta_h1 == 0
      and r.transitions[2].one_skeleton_metric_changed)
f = r.face_adjacency
check("unit dual face distance", f.shared_edge_count == 1
      and f.dual_face_distance == 1)
check("exact dihedral proxy", (f.normal_dot_product, f.first_normal_squared_length,
      f.second_normal_squared_length, f.squared_cosine) == (-1, 1, 3, (1, 3)))
check("disjoint rename loses face distance", f.disjoint_rename_dual_distance is None
      and f.disjoint_rename_preserves_individual_face_geometry)

print("\nC. Classification controls\n--------------------------")
c = r.controls
check("same skeleton different H1", c.filled_and_unfilled_one_skeleton_isometric
      and not c.filled_and_unfilled_h1_equal)
check("sign isometry loses orientation", c.sign_reversal_preserves_lengths_angles_area
      and not c.sign_reversal_preserves_oriented_h)
check("history/formal isometry loses meaning", c.formal_and_history_admitted_faces_isometric
      and not c.formal_and_history_semantics_equal)
check("collapse support not invariant", c.elementary_collapse_preserves_homology
      and not c.elementary_collapse_preserves_support_metric)
check("no classifier claim", not c.metric_classifies_coherence
      and not c.metric_selects_semantic_admission)
check("six useful features", len(r.useful_dynamic_features) == 6)
check("no intrinsic/curvature theorem", not r.intrinsic_metric_claimed
      and not r.curvature_theorem_claimed)

print("\nD. Commit scope\n---------------")
check("parent Work251", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
