#!/usr/bin/env python3
"""Experiment 250: Work-235 HDAG homotopy-fiber gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp250 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import hdag_homotopy_fiber_resolution as work  # noqa: E402


PARENT = "9836564"
SOURCE_HASH = "28cdb948ee247c9957e62f6b58c06f87f26a5f936e076358c9527b8b31ef0091"
SCOPE = {"apoly/hdag_homotopy_fiber_resolution.py",
         "experiments/exp250_hdag_homotopy_fiber_resolution.py", "work-235.md"}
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
print("\nA. Realization-loss fiber\n-------------------------")
check("source hash", sha("apoly/hdag_homotopy_fiber_resolution.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK235_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work235_report(r))
check("three pins", len(r.source_pins) == 3 and r.source_pins_ok)
l = r.lineage
check("40-to-6 kernel", (l.word_count, l.semantic_count, l.fold_kernel_rank)
      == (40, 6, 34))
check("raw fiber H0", l.discrete_fiber_ranks == (6, 40, 0)
      and l.discrete_fiber_free_homology == (0, 34, 0))
check("transition fiber acyclic", l.transition_fiber_ranks == (6, 40, 34)
      and l.transition_fiber_acyclic)
check("explicit contraction", l.contraction_checks == 3
      and l.contraction_failures == 0)
check("minimal forest", l.transition_edges_span_fold_kernel
      and l.forest_edge_count == l.forest_edge_lower_bound == 34)
attack("comparison not equivalence", l.comparison_fiber_chain_map
       and not l.comparison_fiber_quasi_isomorphism)
attack("root not canonical", not l.root_choice_canonical)

print("\nB. History fiber\n----------------")
h = r.history
check("unfilled H1", h.unfilled_free_homology == (0, 0, 1, 0))
check("cycle", h.cycle_vector == (1, 1, -1)
      and h.cycle_closed_before_fill and not h.cycle_is_boundary_before_fill)
check("2-cell kills cycle", h.formal_two_cell_boundary == h.cycle_vector
      and h.formal_two_cell_kills_cycle and h.filled_fiber_acyclic)
attack("fill not history", h.all_pairs_witnessed and not h.joint_history_witnessed
       and not h.formal_fill_certifies_joint_history)
attack("fiber map not quasi-iso", h.comparison_fiber_chain_map
       and not h.comparison_fiber_quasi_isomorphism)

print("\nC. Cech dimension ladder\n------------------------")
c = r.cech
check("334 edges", c.comparison_edge_count == 334
      and c.transition_boundary_rank == 34)
check("300 edge cycles", c.one_skeleton_cycle_rank == 300)
check("3118 triangles fill H1", c.comparison_triangle_count == 3118
      and c.triangle_boundary_rank == 300 and c.H1_free_rank_after_triangles == 0)
check("integral saturation", c.local_smith_nonunit_count == 0)
attack("2-skeleton not acyclic", c.truncated_H2_free_rank == 2818
       and not c.cech_two_skeleton_is_acyclic)
attack("no all-length inference", not c.all_length_cech_claimed)
check("four dimension duties", len(c.dimension_ladder) == 4)

print("\nD. Scope attacks\n----------------")
ctrl = r.controls
attack("fiber not literal kernel", not ctrl.fiber_called_literal_kernel)
attack("forest not canonical", not ctrl.forest_called_canonical)
attack("formal fill not history semantics", not ctrl.formal_fill_called_history)
attack("Q cannot fix non-chain reverse", not ctrl.Q_used_to_repair_non_chain_reverse)
attack("homology does not infer HDAG meaning", not ctrl.hdag_semantics_inferred_from_homology)
attack("no global dimension ontology", not ctrl.global_object_per_dimension_ontology)
check("not promoted", not r.theorem_claimed)

print("\nE. Commit scope\n---------------")
check("parent Work234", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("twelve attacks", ATTACKS == 12)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
