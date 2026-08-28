#!/usr/bin/env python3
"""Experiment 252: Work-237 correction-support geometry gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp252 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import correction_support_geometry as work  # noqa: E402


PARENT = "c6d3aca"
SOURCE_HASH = "c62f11286561b85d6c29282bdde8bc27f4b4ecdff509d58dfb4341b5d0ab387b"
SCOPE = {"apoly/correction_support_geometry.py",
         "experiments/exp252_correction_support_geometry.py", "work-237.md"}
PASS = FAIL = ATTACKS = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def attack(label, condition):
    global ATTACKS
    check(label, condition); ATTACKS += condition is True


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check()
rows = {row.identifier: row for row in r.correction_geometries}
print("\nA. Actual correction support geometry\n-------------------------------------")
check("source hash", sha("apoly/correction_support_geometry.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK237_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work237_report(r))
check("six pins", len(r.source_pins) == 6 and r.source_pins_ok)
check("factor star", rows["factor/Q"].nonzero_count == 3
      and rows["factor/Q"].forman_edge_score_census == ((0, 3),))
check("EML edge", rows["eml/Q"].nonzero_count == 1
      and rows["eml/Q"].forman_edge_score_census == ((2, 1),))
check("conormal K3,2", (rows["factor-conormal/Q"].nonzero_count,
      rows["factor-conormal/Q"].cycle_rank,
      rows["factor-conormal/Q"].matrix_rank) == (6, 2, 1))
check("branch matching", (rows["eml-branch/Q"].nonzero_count,
      rows["eml-branch/Q"].component_count,
      rows["eml-branch/Q"].matrix_rank) == (2, 2, 2))
check("parallel versus orthogonal", rows["factor-conormal/Q"].column_angle_census
      == (("parallel", 3),) and rows["eml-branch/Q"].column_angle_census
      == (("orthogonal", 1),))

print("\nB. Coefficient distortion and discriminator\n-------------------------------------------")
c = r.coefficients
check("same rank-two output", c.same_output_rank)
check("conormal length squared x2", c.conormal_squared_length_ratio == 2)
check("branch isometric directions", c.branch_squared_length_ratio_profile == (1, 1)
      and c.branch_deck_isometry)
check("fanout versus duplication", c.conormal_connected_fanout
      and not c.same_support_geometry and "fan-out" in c.geometric_discriminator)

print("\nC. HDAG transition angles and curvature proxy\n----------------------------------------------")
t = r.transitions
check("34 unit forest edges", t.edge_count == t.combinatorial_unit_lengths == 34)
check("incidence norm sqrt2", t.incidence_squared_length_census == ((2, 34),))
check("60/90 angle split", t.same_fiber_pair_count == 113
      and t.cross_fiber_pair_count == 448)
check("Forman proxy census", t.forman_edge_score_census
      == ((-6, 27), (0, 3), (1, 4)))
attack("metric cannot select root", t.root_choice_changes_boundary
       and not t.root_choice_changes_metric_profile
       and not t.metric_selects_canonical_root)

print("\nD. H geometry controls\n----------------------")
h = r.coherence
check("same active H graph", h.active_support_profiles_equal and h.degree_spans_equal)
attack("ambient/type still differ", not h.ambient_matrix_shapes_equal
       and not h.semantic_roles_equal)
attack("Q support does not predict H", not h.Q_support_predicts_H_existence)
attack("support misses proof orientation", h.sign_reversal_is_support_isometry
       and not h.sign_reversal_preserves_oriented_proof)

print("\nE. Discovery discipline\n-----------------------")
d = r.discoveries
check("four useful relations", len(d.useful_relations) == 4)
check("four failed correlations", len(d.failed_correlations) == 4)
check("seven extraction features", len(d.extraction_features) == 7)
attack("no theorem promoted", not d.theorem_promoted)
ctrl = r.controls
attack("metric not intrinsic", not ctrl.unit_support_metric_called_intrinsic)
attack("proxy not geometric curvature", not ctrl.forman_score_called_geometric_curvature)
attack("inactive basis retained", not ctrl.inactive_basis_erased_from_type)
attack("sign retained", not ctrl.matrix_sign_erased_from_proof)
attack("metric not semantics", not ctrl.equal_metric_called_equal_semantics)
attack("correlation not causation", not ctrl.correlation_called_causation)
attack("no hardware cost inferred", not ctrl.hardware_cost_inferred)

print("\nF. Commit scope\n---------------")
check("parent Work236", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("twelve attacks", ATTACKS == 12, ATTACKS)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
