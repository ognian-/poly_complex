#!/usr/bin/env python3
"""Experiment 236: Work-221 HDAG/transition-resolution bridge gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp236 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import hdag_transition_resolution_bridge as work  # noqa: E402


PARENT = "7fed7a6"
SOURCE_HASH = "8e6336a86642132273a5e67e78d6a557db5924160c963f9c7a5015bf67d8b59e"
SCOPE = {
    "apoly/hdag_transition_resolution_bridge.py",
    "experiments/exp236_hdag_transition_resolution_bridge.py",
    "work-221.md",
}
THEORY12 = "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"
LEDGER12 = "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"
PASS = FAIL = ATTACK_PASS = 0


def section(label): print("\n" + label + "\n" + "-" * len(label))
def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))
def attack(label, condition):
    global ATTACK_PASS
    check(label, condition); ATTACK_PASS += condition is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.self_check(); line = report.lineage; history = report.history

section("A. Frozen typed bridge")
check("A source hash", sha("apoly/hdag_transition_resolution_bridge.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK221_IDENTIFIER)
check("A verifies", work.verify_work221_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A five pins", len(report.source_pins) == 5 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)

section("B. Bounded lineage resolution")
check("B 40 to 6", (line.word_count, line.semantic_count) == (40, 6))
check("B fibers", line.fiber_profile == ((3, 2), (4, 1), (10, 3)))
check("B forest", (line.transition_edge_count, line.transition_boundary_rank,
      line.forest_component_count) == (34, 34, 6))
check("B strict Q0", line.strict_square and line.correction_is_zero
      and line.corrected_cone_chain_map)
check("B discrete loss", line.discrete_cone_homology_free_ranks == (0, 34, 0))
check("B transition resolves", line.transition_cone_homology_free_ranks == (0, 0, 0)
      and line.transition_resolves_loss)
check("B comparison not quasiiso", not line.cone_comparison_quasi_isomorphism)
check("B reverse obstruction", line.attempted_reverse_chain_residual_rank == 34
      and not line.reverse_failure_repairable_by_square_Q)
check("B root choice", line.root_choice_changes_boundary and line.root_choices_same_homology)

section("C. Pairwise-without-joint fill")
check("C pairs not joint", history.all_pairs_witnessed and not history.joint_history_witnessed)
check("C strict Q0", history.strict_square and history.corrected_cone_chain_map)
check("C unfilled class", history.unfilled_cone_homology_free_ranks == (0, 0, 1, 0))
check("C filled acyclic", history.filled_cone_homology_free_ranks == (0, 0, 0, 0))
check("C fill kills", history.formal_fill_kills_rank_one_class)
check("C not semantic", not history.formal_fill_certifies_joint_history)
check("C reverse obstruction", history.attempted_reverse_chain_residual_rank == 1)

section("D. Relation and attacks")
check("D object-per-dimension gain", "objects, transitions, and relations"
      in report.boundary.object_per_dimension_gain)
check("D two comparisons", (report.literal_comparison_count,
      report.strict_q_zero_count, report.exact_reverse_obstruction_count) == (2, 2, 2))
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D twelve attacks", ATTACK_PASS == 12)
check("D six nonclaims", len(report.nonclaims) == 6)

section("E. Descent and exact scope")
check("E parent Work220", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
