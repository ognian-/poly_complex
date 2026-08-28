#!/usr/bin/env python3
"""Experiment 266: Work-251 HDAG joint-history descent."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp266 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import hdag_joint_history_descent as work  # noqa: E402


PARENT = "3810281"
SOURCE_HASH = "558ed876de4023a49d3c14dc2c807593a63688382cf0452af03333e7bdcbb7a0"
SCOPE = {
    "apoly/hdag_joint_history_descent.py",
    "experiments/exp266_hdag_joint_history_descent.py",
    "work-251.md",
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


r = work.self_check(); x, j, a, p = r.context, r.joint, r.adapter, r.pairwise_only
print("\nA. Trusted HDAG boundary\n-----------------------")
check("source hash", sha("apoly/hdag_joint_history_descent.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work251_report(r))
check("source pins", r.source_pins_ok and len(r.source_pins) == 3)
check("old builder not replayed", not x.prior_builder_replayed)
check("40-to-6 fold", (x.occurrence_words, x.realized_states,
      x.fold_kernel_rank, x.minimal_transition_edges) == (40, 6, 34, 34))
check("old formal/history separation", x.formal_face_kills_cycle
      and not x.formal_face_certifies_joint_history)
check("Cech ladder retained", (x.cech_edge_count, x.cech_cycle_rank,
      x.cech_triangle_count, x.cech_triangle_boundary_rank,
      x.cech_truncated_h2_rank) == (334, 300, 3118, 300, 2818))

print("\nB. Source-supplied joint history\n-------------------------------")
check("three rich presentations", len(r.presentations) == 3
      and all(row.occurrence_rich for row in r.presentations))
check("same folded endpoint", len({row.folded_endpoint for row in r.presentations}) == 1)
check("three pair histories", len(r.pair_histories) == 3
      and all(row.source_witness_supplied for row in r.pair_histories))
check("one common joint parent", j.all_pairs_restrict_from_same_joint_witness)
check("history boundary exact", j.boundary_exact
      and j.restriction_boundary == (1, 1, -1))
check("history H admitted", j.source_joint_history_admitted
      and r.history_native_h_when_joint_witness_supplied)
check("direct/pasted sign", j.history_h_coefficient == 1
      and j.direct_minus_pasted_h_coefficient == -1)

print("\nC. Forgetful and negative controls\n----------------------------------")
check("forgetful chain adapter", a.source_dimensions == a.target_dimensions
      and a.boundary_commutes and a.q_h_equation_preserved)
check("history forgotten", not a.occurrence_trace_retained
      and not a.joint_history_identifier_retained)
check("history not reflected", not a.historical_admission_reflected)
check("pairwise-only formal cycle", p.pair_count == 3
      and p.formal_edge_cycle_closed and p.formal_face_can_be_adjoined)
check("pairwise-only not joint", not p.pair_records_have_common_joint_parent
      and not p.source_joint_history_admitted)
check("endpoint/formal fill insufficient", not p.endpoint_equality_infers_joint_history
      and not p.formal_fill_infers_joint_history)
check("semantics not identified", not r.every_formal_h_is_history_claimed
      and not r.hdag_and_cellular_semantics_identified)

print("\nD. Commit scope\n---------------")
check("parent Work250", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
