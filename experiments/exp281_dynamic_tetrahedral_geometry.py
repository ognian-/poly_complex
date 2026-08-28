#!/usr/bin/env python3
"""Experiment 281: Work-266 dynamic tetrahedral geometry."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp281 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import dynamic_tetrahedral_geometry as work  # noqa: E402


PARENT = "fff02f6"
SOURCE_HASH = "2035b7e698570f32661e3282ff0231d2fd9c5c8fb2262ade4f0ba0a31cefd5a2"
SCOPE = {
    "apoly/dynamic_tetrahedral_geometry.py",
    "experiments/exp281_dynamic_tetrahedral_geometry.py",
    "work-266.md",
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


r = work.self_check(); m, t, a = r.metric, r.trajectory, r.attacks
print("\nA. Exact three-dimensional metric\n--------------------------------")
check("source hash", sha("apoly/dynamic_tetrahedral_geometry.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK266_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work266_report(r))
check("three source pins", len(r.source_pins) == 3 and r.source_pins_ok)
check("unit edges", m.edge_squared_lengths == (1, 1, 1, 1, 1, 1)
      and m.edge_length_uniform)
check("area and volume", m.face_area_squared == ("3/16",) * 4
      and m.volume_squared == "1/72" and m.volume_nonzero)
check("dihedral data", (m.internal_dihedral_cosine, m.outward_normal_cosine)
      == ("1/3", "-1/3"))
check("boundary curvature", m.vertex_curvature_pi_units == ("1",) * 4
      and m.total_boundary_curvature_pi_units == "4")
check("dual K4", (m.dual_face_vertices, m.dual_face_edges, m.dual_face_diameter)
      == (4, 6, 1))

print("\nB. Dynamic trajectory\n---------------------")
check("five stages", len(t.stages) == 5)
check("cell counts", tuple(x.cell_counts for x in t.stages)
      == ((4, 3, 0, 0), (4, 6, 0, 0), (4, 6, 4, 0),
          (4, 6, 4, 1), (4, 6, 3, 0)))
check("H1 trajectory", tuple(x.h1_rank for x in t.stages) == (0, 3, 0, 0, 0))
check("H2 trajectory", tuple(x.h2_rank for x in t.stages) == (0, 0, 1, 0, 0))
check("shortcut effect", t.tree_to_complete_reduces_distortion
      and t.complete_edges_create_cycle_rank == 3)
check("face and volume effects", t.faces_kill_h1_and_create_h2
      and t.volume_kills_h2)
check("volume boundary-isometric", not t.volume_changes_one_skeleton_metric
      and not t.volume_changes_boundary_face_metric
      and t.shell_and_fill_boundary_isometric and not t.shell_and_fill_h2_equal)
check("collapse effect", t.collapse_preserves_contractibility
      and t.collapse_changes_support_geometry)

print("\nC. Classifier attacks\n---------------------")
check("orientation attack", a.reversed_volume_unsigned_metrics_equal
      and not a.reversed_volume_oriented_equation_equal)
check("coplanar attack", a.coplanar_embedding_volume_squared == "0"
      and a.coplanar_same_incidence and not a.coplanar_geometry_supplies_k)
check("adjacency attack", a.disjoint_face_copy_area_squared == ("3/16",) * 4
      and a.disjoint_face_copy_dual_edges == 0
      and not a.per_face_metrics_recover_adjacency)
check("no metric classifier", not a.metric_classifier_exists)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work265", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
