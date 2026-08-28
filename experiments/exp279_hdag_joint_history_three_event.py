#!/usr/bin/env python3
"""Experiment 279: Work-264 HDAG joint-history three-event."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp279 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import hdag_joint_history_three_event as work  # noqa: E402


PARENT = "98bdf0c"
SOURCE_HASH = "7021fdeb79a1c0311637d986f9b8e564940b9b2a28a8bc0eae3d160bd9af9abe"
SCOPE = {
    "apoly/hdag_joint_history_three_event.py",
    "experiments/exp279_hdag_joint_history_three_event.py",
    "work-264.md",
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


r = work.self_check(); j, a, b = r.joint_three_event, r.adapter, r.boundary_only
print("\nA. Source history carrier\n-------------------------")
check("source hash", sha("apoly/hdag_joint_history_three_event.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK264_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work264_report(r))
check("three source pins", len(r.source_pins) == 3 and r.source_pins_ok)
check("four occurrence-rich presentations", len(r.presentations) == 4
      and len({x.folded_endpoint for x in r.presentations}) == 1
      and all(x.occurrence_rich for x in r.presentations))
check("six witnessed pair histories", len(r.pair_histories) == 6
      and all(x.endpoint_fold_equal and x.source_witness_supplied
              for x in r.pair_histories))
check("four admitted face histories", len(r.face_histories) == 4
      and all(x.boundary_exact and x.source_joint_triangle_admitted
              for x in r.face_histories))

print("\nB. Supplied history three-event\n-------------------------------")
check("four face restrictions", j.bound_face_histories
      == tuple(x.identifier for x in r.face_histories))
check("tetrahedral orientation", j.restriction_signs
      == j.restriction_boundary == (-1, 1, -1, 1))
check("one common parent", j.all_faces_restrict_from_same_event
      and j.all_child_pairs_traceable)
check("boundary and boundary squared", j.boundary_exact
      and j.boundary_of_boundary_zero)
check("history-native K", j.source_joint_three_event_admitted
      and (j.history_k_coefficient, j.direct_convention_k_coefficient) == (1, -1)
      and r.history_native_k_when_three_event_supplied)

print("\nC. Forgetful and negative controls\n---------------------------------")
check("dimension-preserving adapter", a.source_dimensions
      == a.target_dimensions == (4, 6, 4, 1))
check("all boundaries commute", a.d1_commutes and a.d2_commutes
      and a.d3_commutes and a.q_h_k_equations_preserved)
check("history identifiers forgotten", not a.occurrence_traces_retained
      and not a.pair_history_identifiers_retained
      and not a.joint_face_identifiers_retained
      and not a.joint_three_event_identifier_retained)
check("adapter not reflective", not a.historical_admission_reflected)
check("formal shell control", b.formal_tetrahedral_shell_closed
      and b.formal_volume_can_be_adjoined)
check("unrelated parents rejected", not b.face_records_have_common_three_event_parent
      and b.one_corrupt_parent_rejected
      and not b.source_joint_three_event_admitted)
check("formal data does not infer event", not b.endpoint_equality_infers_three_event
      and not b.formal_volume_infers_three_event)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work263", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
