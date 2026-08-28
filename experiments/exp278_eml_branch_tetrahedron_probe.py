#!/usr/bin/env python3
"""Experiment 278: Work-263 EML branch tetrahedron probe."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp278 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import eml_branch_tetrahedron_probe as work  # noqa: E402


PARENT = "d3459e9"
SOURCE_HASH = "dab0889791e0a4b9bb03b7aaba7a4b24e94a95eec4078b48b5284d9b0c5bf700"
SCOPE = {
    "apoly/eml_branch_tetrahedron_probe.py",
    "experiments/exp278_eml_branch_tetrahedron_probe.py",
    "work-263.md",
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


r = work.self_check(); c, f, m, h, d = (r.cover, r.flat_panel, r.monodromy,
                                        r.higher_defect, r.disposition)
print("\nA. Logarithm-cover semantics\n----------------------------")
check("source hash", sha("apoly/eml_branch_tetrahedron_probe.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK263_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work263_report(r))
check("three source pins", len(r.source_pins) == 3 and r.source_pins_ok)
check("cover and deck group", c.base == "C^x" and c.deck_group == "Z"
      and c.logarithm_input_domain == "y != 0")
check("circle obstruction", c.circle_chain_h1 == "Z" and c.circle_chain_h2 == "0"
      and c.winding_classifies_loop_lifts)
check("zero versus nonzero winding", c.zero_winding_bounds_avoiding_disk
      and not c.nonzero_winding_bounds_avoiding_disk)

print("\nB. Honest flat branch panel\n---------------------------")
check("branch potentials", f.branch_potentials == (0, 1, -1, 2))
check("six transitions", f.transition_integers == (1, -1, 2, -2, 1, 3))
check("four face cocycles vanish", f.face_cocycle_values == (0, 0, 0, 0)
      and f.all_faces_flat)
check("volume strictly flat", f.volume_cocycle_value == 0
      and f.volume_strictly_flat)
check("coboundary squared", f.delta1_delta0_zero and f.delta2_delta1_zero)
check("native zero lift, no nonzero H/K", f.native_zero_winding_face_lift
      and not f.nonzero_native_h and not f.nonzero_native_k)

print("\nC. Monodromy and higher attacks\n-------------------------------")
check("winding face defect", m.face_defect == (1, 1, 0, 0)
      and m.winding_on_face012 == 1)
check("winding obstructs lift", not m.face012_log_lift_exists
      and not m.nonflat_transition_called_branch_atlas
      and not m.face_defect_is_filler)
check("defect remains closed", m.tetrahedral_defect == 0 and m.face_defect_is_closed)
check("injected face fails volume", h.injected_face_data == (1, 0, 0, 0)
      and h.alternating_volume_defect == -1 and not h.closed_face_shell)
check("rank skip is auxiliary", h.formal_rank_skip_would_fill
      and not h.rank_skip_is_native_branch_geometry)
check("previous EML result retained", d.previous_rank_skipped_h_retained
      and not d.previous_rank_skipped_h_promoted_to_native)
check("three reopening paths", len(d.reopening_paths) == 3
      and not d.generic_eml_no_go_claimed)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work262", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
